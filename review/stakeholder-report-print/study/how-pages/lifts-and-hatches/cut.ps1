param($png, $h, $names)
Add-Type -AssemblyName System.Drawing
$im = [System.Drawing.Bitmap]::FromFile($png); $i = 0
foreach ($n in $names.Split(',')) { $r = New-Object System.Drawing.Rectangle 0, ($i*$h), $im.Width, $h; $c = $im.Clone($r, $im.PixelFormat); $c.Save($n, [System.Drawing.Imaging.ImageFormat]::Png); $c.Dispose(); $i++ }
$im.Dispose()
