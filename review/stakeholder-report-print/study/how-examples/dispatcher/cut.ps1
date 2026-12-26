$d='C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher/'; Add-Type -AssemblyName System.Drawing
$i=[Drawing.Bitmap]::FromFile($d+'_all.png'); $n=[math]::Floor($i.Height/10)
for($k=0;$k -lt 10;$k++){$r=New-Object Drawing.Rectangle 0,($k*$n),$i.Width,$n;$c=$i.Clone($r,$i.PixelFormat);$c.Save($d+'p'+($k+1)+'.png');$c.Dispose()};$i.Dispose()
