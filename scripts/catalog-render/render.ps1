param(
    [string]$StyleFile = (Join-Path $PSScriptRoot 'style.json'),
    [string[]]$Only = @(),
    [ValidateSet('TOP', 'BOTTOM')][string[]]$Faces = @('TOP', 'BOTTOM'),
    [switch]$PrepareOnly
)
$ErrorActionPreference = 'Stop'

function Resolve-RepoPath([string]$Path, [string]$Repo) {
    if ($Path.StartsWith('~/')) { return Join-Path $env:USERPROFILE $Path.Substring(2).Replace('/', '\') }
    if ([IO.Path]::IsPathRooted($Path)) { return $Path }
    return Join-Path $Repo $Path
}

function Invariant-Number($Value) {
    return [Convert]::ToString($Value, [Globalization.CultureInfo]::InvariantCulture)
}

function Composite-Preview([string]$Source, [string]$Destination, $Style, [bool]$WithBrand, [string]$LogoPath) {
    $render = [Drawing.Image]::FromFile($Source)
    $canvas = [Drawing.Bitmap]::new($render.Width, $render.Height)
    $graphics = [Drawing.Graphics]::FromImage($canvas)
    $graphics.CompositingQuality = [Drawing.Drawing2D.CompositingQuality]::HighQuality
    $graphics.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    try {
        $graphics.Clear([Drawing.ColorTranslator]::FromHtml($Style.image.background_hex))
        if ($Style.image.background_file) {
            $pattern = [Drawing.Image]::FromFile((Join-Path $PSScriptRoot $Style.image.background_file))
            try {
                # Anchor the crop at the left so square boards use only the original tile.
                $scale = [Math]::Max($canvas.Width / $pattern.Width, $canvas.Height / $pattern.Height)
                $graphics.DrawImage($pattern, 0, 0, [int][Math]::Ceiling($pattern.Width * $scale), [int][Math]::Ceiling($pattern.Height * $scale))
            } finally {
                $pattern.Dispose()
            }
        }
        $graphics.DrawImageUnscaled($render, 0, 0)
    } finally {
        $graphics.Dispose()
        $render.Dispose()
    }
    try {
        if ($WithBrand) {
            Add-CatalogBranding $canvas $Style.branding $LogoPath $footprintPath
        }
        $canvas.Save($Destination, [Drawing.Imaging.ImageFormat]::Png)
    } finally {
        $canvas.Dispose()
    }
}

. (Join-Path $PSScriptRoot 'branding.ps1')
$repo = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$style = Get-Content -LiteralPath $StyleFile -Raw | ConvertFrom-Json
$kicadCli = Resolve-RepoPath $style.kicad.executable $repo
$easyEdaLibrary = Resolve-RepoPath $style.kicad.easyeda_model_library $repo
$logoPath = Resolve-RepoPath $style.branding.logo_file $repo
$outputDir = Resolve-RepoPath $style.image.output_directory $repo
$viewerSettings = Join-Path $PSScriptRoot $style.kicad.viewer_settings
if (-not (Test-Path -LiteralPath $kicadCli)) { throw "KiCad CLI missing: $kicadCli" }
if (-not (Test-Path -LiteralPath $viewerSettings)) { throw "Viewer settings missing: $viewerSettings" }
$viewer = Get-Content -LiteralPath $viewerSettings -Raw | ConvertFrom-Json
$catalogPreset = @($viewer.layer_presets | Where-Object { $_.name -eq 'Circuit Nodes catalog' })
if ($catalogPreset.Count -ne 1) { throw 'Exactly one Circuit Nodes catalog layer preset is required.' }
foreach ($requiredMaterial in @('', 'copper', 'copper_bottom', 'solderpaste', 'plated_barrels')) {
    $material = @($catalogPreset[0].colors | Where-Object { $_.layer -eq $requiredMaterial })
    if ($material.Count -ne 1 -or -not $material[0].color -or $material[0].color -match '^rgb\(0,\s*0,\s*0\)$') {
        throw "Catalog metallic material '$requiredMaterial' needs an explicit non-black color in kicad-viewer.json."
    }
}
if ($style.branding.enabled -and -not (Test-Path -LiteralPath $logoPath)) {
    throw "Logo missing: $logoPath"
}
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
Add-Type -AssemblyName System.Drawing

$workDir = Join-Path $PSScriptRoot '.work'
New-Item -ItemType Directory -Force -Path $workDir | Out-Null
$configHome = Join-Path $workDir 'kicad-config'
$configVersion = Join-Path $configHome '10.0'
New-Item -ItemType Directory -Force -Path $configVersion | Out-Null
Copy-Item -LiteralPath $viewerSettings -Destination (Join-Path $configVersion '3d_viewer.json') -Force
$modelRoot = Join-Path (Split-Path (Split-Path $kicadCli -Parent) -Parent) 'share/kicad/3dmodels'
if ($style.branding.enabled) {
    $footprintPath = Join-Path (Split-Path $modelRoot -Parent) ('footprints/' + $style.branding.kicad_footprint)
    if (!$PrepareOnly -and !(Test-Path -LiteralPath $footprintPath)) { throw "KiCad logo missing: $footprintPath" }
}
$modelRoot = $modelRoot.Replace('\', '/')
$lighting = $style.lighting
$direction = [string]$style.camera.tilt_direction
switch ($direction) {
    'left-bottom'  { $xSign = -1; $ySign =  1 }
    'left-top'     { $xSign =  1; $ySign =  1 }
    'right-bottom' { $xSign = -1; $ySign = -1 }
    'right-top'    { $xSign =  1; $ySign = -1 }
    default { throw "Unknown tilt_direction '$direction'. Use left-bottom, left-top, right-bottom, or right-top." }
}
$xDegrees = $xSign * [double]$style.camera.vertical_tilt_degrees
$yDegrees = $ySign * [double]$style.camera.horizontal_tilt_degrees
$edgeRoll = $xSign * $ySign * [double]$style.camera.edge_level_degrees
$oldConfigHome = $env:KICAD_CONFIG_HOME
try {
    $env:KICAD_CONFIG_HOME = $configHome
    foreach ($example in $style.examples) {
        if ($Only.Count -gt 0 -and $Only -notcontains $example.name) { continue }
        $source = Resolve-RepoPath $example.board_file $repo
        if (-not (Test-Path -LiteralPath $source)) { throw "Board missing: $source" }
        $name = $example.name
        $renderBoard = Join-Path $workDir "$name-render-only.kicad_pcb"
        $board = [IO.File]::ReadAllText($source)
        if ($name -eq 'component_motor-with-propeller') {
            $board = $board.Replace('(attr exclude_from_pos_files)', '(attr through_hole)')
            $motor = Join-Path (Split-Path $source -Parent) 'motor-with-propeller.step'
            $solid = Join-Path $workDir 'motor-opaque.step'
            $step = [IO.File]::ReadAllText($motor) -replace 'SURFACE_STYLE_TRANSPARENT\([\d.]+\)', 'SURFACE_STYLE_TRANSPARENT(0.)'
            [IO.File]::WriteAllText($solid, $step, [Text.UTF8Encoding]::new($false))
            $board = $board.Replace('${KIPRJMOD}/motor-with-propeller.step', $solid.Replace('\', '/'))
        }
        if ($name -eq 'component_potentiometer_slider_screw-mounted') {
            # Raise only the green knob to clear the PCB above the recessed slider.
            $slider = 'easyeda2kicad.3dshapes/RES-ADJ-TH_RS45111A900F'
            $step = [IO.File]::ReadAllText((Join-Path $easyEdaLibrary "$slider.step"))
            $placement = "CARTESIAN_POINT('',(22.5,0.,0.5))"
            if (!$step.Contains($placement)) { throw 'Check slider knob placement in the STEP model.' }
            $preview = Join-Path $workDir 'slider-screw-mounted.step'
            [IO.File]::WriteAllText($preview, $step.Replace($placement, "CARTESIAN_POINT('',(22.5,0.,2.2))"), [Text.UTF8Encoding]::new($false))
            $board = $board.Replace('${EASYEDA2KICAD}/' + $slider + '.wrl', $preview.Replace('\', '/'))
        }
        # Hand-mounted banana jacks are excluded from assembly files but visible in previews.
        if ($example.banana_jacks) {
            $board = [regex]::Replace($board, '(?ms)^\t\(footprint "[^"]+:MountingHole_6mm_Node".*?^\t\)', [Text.RegularExpressions.MatchEvaluator]{
                param($match)
                $match.Value -replace '\(attr (through_hole )?exclude_from_pos_files exclude_from_bom\)', '(attr through_hole)'
            })
        }
        # J2 has mutually exclusive assemblies. Only change the preview copy.
        if ($example.led_precision_socket) {
            $smt = '${EASYEDA2KICAD}/easyeda2kicad.3dshapes/CONN-SMD_HC-PM254-5.0H-2X3PS-02A.wrl'
            if (-not $board.Contains($smt) -or -not $board.Contains('(xyz 0 -1.27 0.4)')) {
                throw 'LED socket models changed. Check the precision assembly offsets.'
            }
            $board = $board.Replace($smt, '${KIPRJMOD}/../../assets/3dmodels/LED_precision_1x02.wrl')
            $board = $board.Replace('(xyz 0 0 0.5)', '(xyz 0 0 -1.6)').Replace('(xyz -0 -0 180)', '(xyz 180 0 0)')
            $board = $board.Replace('(xyz 0 -1.27 0.4)', '(xyz 0 -1.27 -5.7)')
        }
        # Normalize render-only stackup layers regardless of their source colors.
        $board = [regex]::Replace($board, '(?ms)^\t\t\t\(layer "([^"]+)".*?^\t\t\t\)', [Text.RegularExpressions.MatchEvaluator]{
            param($match)
            $layer = $match.Groups[1].Value
            $color = if ($layer -match '^[FB]\.Mask$') { $style.board.solder_mask_hex_rgba }
                elseif ($layer -match '^[FB]\.SilkS$') { $style.board.silkscreen_hex_rgba }
                elseif ($layer -match '^dielectric ') { $style.board.substrate_hex_rgba }
                else { $null }
            if (-not $color) { return $match.Value }
            $colorEntry = '(color "' + $color + '")'
            if ($match.Value -match '\(color "[^"]*"\)') {
                return [regex]::Replace($match.Value, '\(color "[^"]*"\)', $colorEntry)
            }
            return $match.Value -replace '(\(layer "[^"]+"\r?\n)', ('$1' + "`t`t`t`t" + $colorEntry + "`n")
        })
        if ($null -ne $example.solder_mask_thickness_mm) {
            $maskThickness = Invariant-Number $example.solder_mask_thickness_mm
            $maskPattern = '(\(layer "[FB]\.Mask"\s+\(type "[^"]+"\)\s+\(color "[^"]+"\)\s+\(thickness )[-\d.]+(\))'
            $board = [regex]::Replace($board, $maskPattern, [Text.RegularExpressions.MatchEvaluator]{
                param($match)
                $match.Groups[1].Value + $maskThickness + $match.Groups[2].Value
            })
        }
        foreach ($version in @(8, 9, 10)) {
            $board = $board.Replace('${KICAD' + $version + '_3DMODEL_DIR}', $modelRoot)
        }
        $board = $board.Replace('${EASYEDA2KICAD}', $easyEdaLibrary.Replace('\', '/'))
        $board = $board.Replace('${KIPRJMOD}', (Split-Path $source -Parent).Replace('\', '/'))
        # Older KiCad boards may name standard WRL models now supplied as STEP.
        # Resolve the equivalent in the render-only copy and reject missing models.
        $board = [regex]::Replace($board, '\(model "([^"]+)"', [Text.RegularExpressions.MatchEvaluator]{
            param($match)
            $modelPath = $match.Groups[1].Value
            if (-not (Test-Path -LiteralPath $modelPath)) {
                $stepPath = [IO.Path]::ChangeExtension($modelPath, '.step')
                if ($modelPath.StartsWith($modelRoot) -and $modelPath.EndsWith('.wrl') -and (Test-Path -LiteralPath $stepPath)) {
                    return '(model "' + $stepPath + '"'
                }
                throw "3D model missing for ${name}: $modelPath"
            }
            return $match.Value
        })
        [IO.File]::WriteAllText($renderBoard, $board, [Text.UTF8Encoding]::new($false))
        if ($PrepareOnly) {
            Write-Output $renderBoard
            continue
        }

        $shortSideMm = [Math]::Min([double]$example.board_width_mm, [double]$example.board_height_mm)
        if ($shortSideMm -le 0) { throw "Invalid board dimensions for $name" }
        $width = [int][Math]::Round($style.image.pixels_per_short_side * $example.board_width_mm / $shortSideMm)
        $height = [int][Math]::Round($style.image.pixels_per_short_side * $example.board_height_mm / $shortSideMm)
        if ($null -ne $example.canvas_width_px) { $width = [int]$example.canvas_width_px }
        if ($null -ne $example.canvas_height_px) { $height = [int]$example.canvas_height_px }
        if ($width -le 0 -or $height -le 0) { throw "Invalid canvas dimensions for $name" }
        foreach ($face in $Faces) {
            $side = [string]$style.camera.sides.$face
            if ($example.symbol_on_front) { $side = if ($face -eq 'TOP') { 'top' } else { 'bottom' } }
            if ($side -notin @('top', 'bottom')) { throw "Invalid KiCad side '$side' for $face" }
            $faceRotation = if ($side -eq 'top') { -$edgeRoll } else { $edgeRoll }
            $boardRotation = [double]$example.board_rotation_degrees
            if ($face -eq 'BOTTOM') { $boardRotation += [double]$example.bottom_rotation_degrees }
            $rotation = '{0},{1},{2}' -f $xDegrees, $yDegrees, ($faceRotation + $boardRotation)
            $zoomFactor = if ($null -eq $example.zoom_multiplier) { 1.0 } else { [double]$example.zoom_multiplier }
            if ($face -eq 'BOTTOM' -and $null -ne $example.bottom_zoom_multiplier) {
                $zoomFactor *= [double]$example.bottom_zoom_multiplier
            }
            $zoom = [double]$style.camera.zoom * $zoomFactor
            $transparentPath = Join-Path $workDir "$name-$face-transparent.png"
            $imagePath = Join-Path $outputDir "${name}_$face.png"
            $renderArgs = @('pcb', 'render', '--output', $transparentPath, '--width', "$width", '--height', "$height",
                '--side', $side, '--rotate', $rotation, '--zoom', (Invariant-Number $zoom),
                '--background', 'transparent', '--quality', $style.kicad.quality,
                '--preset', 'Circuit Nodes catalog', '--use-board-stackup-colors',
                '--light-top', (Invariant-Number $lighting.top), '--light-bottom', (Invariant-Number $lighting.bottom),
                '--light-side', (Invariant-Number $lighting.side), '--light-camera', (Invariant-Number $lighting.camera),
                '--light-side-elevation', [string]$lighting.side_elevation_degrees, $renderBoard)
            & $kicadCli @renderArgs | Out-Null
            if ($LASTEXITCODE -ne 0) { throw "KiCad render failed for $name $face (exit $LASTEXITCODE)" }

            if ($face -eq 'TOP' -and $example.top_fade_model) {
                # Blend identical camera passes to avoid glass-like refraction.
                $pattern = '\(model "[^"]*/' + [regex]::Escape($example.top_fade_model) + '"'
                $hidden = [regex]::Replace($board, $pattern, '$0 (hide yes)')
                if ($hidden -eq $board) { throw "Missing fade model for $name" }
                $under = Join-Path $workDir "$name-under.kicad_pcb"
                [IO.File]::WriteAllText($under, $hidden, [Text.UTF8Encoding]::new($false))
                $renderArgs[-1] = $under
                $renderArgs[3] = Join-Path $workDir "$name-under.png"
                & $kicadCli @renderArgs | Out-Null
                if ($LASTEXITCODE) { throw "Underlay render failed for $name" }
                $base = [Drawing.Bitmap]::new($renderArgs[3])
                $overlay = [Drawing.Image]::FromFile($transparentPath)
                $graphics = [Drawing.Graphics]::FromImage($base)
                $attributes = [Drawing.Imaging.ImageAttributes]::new()
                try {
                    $matrix = [Drawing.Imaging.ColorMatrix]::new()
                    $matrix.Matrix33 = 0.75
                    $attributes.SetColorMatrix($matrix)
                    $rect = [Drawing.Rectangle]::new(0, 0, $width, $height)
                    $graphics.DrawImage($overlay, $rect, 0, 0, $width, $height, [Drawing.GraphicsUnit]::Pixel, $attributes)
                    $transparentPath = Join-Path $workDir "$name-blended.png"
                    $base.Save($transparentPath, [Drawing.Imaging.ImageFormat]::Png)
                } finally {
                    $attributes.Dispose()
                    $graphics.Dispose()
                    $overlay.Dispose()
                    $base.Dispose()
                }
            }
            Composite-Preview $transparentPath $imagePath $style ([bool]$style.branding.enabled) $logoPath
            Write-Output $imagePath
        }
    }
} finally {
    $env:KICAD_CONFIG_HOME = $oldConfigHome
}
