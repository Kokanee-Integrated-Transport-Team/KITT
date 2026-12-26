param($n)
Add-Type -AssemblyName System.Drawing
$d=Split-Path -Parent $MyInvocation.MyCommand.Path
$b=New-Object System.Drawing.Bitmap "$d\out\$n.png"
$h=1142.4;$st=1159.2;$i=0
while(($i*$st+$h) -le ($b.Height+2)){ $r=New-Object System.Drawing.Rectangle 0,([int]($i*$st)),$b.Width,([int][Math]::Min(1142,$b.Height-$i*$st)); $c=$b.Clone($r,$b.PixelFormat); $c.Save("$d\out\$n-$($i+1).png"); $c.Dispose(); $i++ }
$b.Dispose(); "$n $i"
