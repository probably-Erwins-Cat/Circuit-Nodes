function Add-CatalogBranding($Canvas, $Brand, $LogoPath, $FootprintPath) {
    $logo = [Drawing.Image]::FromFile($LogoPath)
    $graphics = [Drawing.Graphics]::FromImage($Canvas)
    $path = [Drawing.Drawing2D.GraphicsPath]::new()
    try {
        $width = [int]$Brand.logo_width_px
        $height = [int][Math]::Round($logo.Height * $width / $logo.Width)
        $margin = [int]$Brand.corner_padding_px
        $graphics.InterpolationMode = [Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
        $graphics.DrawImage($logo, $margin, ($Canvas.Height - $margin - $height), $width, $height)

        # Use the filled polygons of KiCad's Designed with KiCad silkscreen artwork.
        $footprint = Get-Content -LiteralPath $FootprintPath -Raw
        $culture = [Globalization.CultureInfo]::InvariantCulture
        foreach ($polygon in ($footprint -split '\(fp_poly' | Select-Object -Skip 1)) {
            $points = [Drawing.PointF[]]@(
                foreach ($xy in [regex]::Matches($polygon, '\(xy\s+([-.0-9]+)\s+([-.0-9]+)\)')) {
                    [Drawing.PointF]::new([float]::Parse($xy.Groups[1].Value, $culture),
                                          [float]::Parse($xy.Groups[2].Value, $culture))
                }
            )
            $path.AddPolygon($points)
        }
        if (!$path.PointCount) { throw "No logo polygons in $FootprintPath" }
        $bounds = $path.GetBounds()
        $scale = $Brand.kicad_width_px / $bounds.Width
        $margin = [int]$Brand.kicad_padding_px
        $graphics.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::AntiAlias
        $graphics.TranslateTransform(($Canvas.Width - $margin - $Brand.kicad_width_px), $margin)
        $graphics.ScaleTransform($scale, $scale)
        $graphics.TranslateTransform(-$bounds.X, -$bounds.Y)
        $graphics.FillPath([Drawing.Brushes]::White, $path)
    } finally {
        $path.Dispose()
        $graphics.Dispose()
        $logo.Dispose()
    }
}
