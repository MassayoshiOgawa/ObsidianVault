param([int]$Segundos = 45, [string]$Saida)
# quem usa a placa de vídeo, a cada segundo (por processo e tipo de motor)
$nomes = @{}; Get-Process | ForEach-Object { $nomes[[string]$_.Id] = $_.ProcessName }
$linhas = New-Object System.Collections.Generic.List[string]
$fim = (Get-Date).AddSeconds($Segundos)
while ((Get-Date) -lt $fim) {
  $c = (Get-Counter '\GPU Engine(*)\Utilization Percentage' -ErrorAction SilentlyContinue).CounterSamples | Where-Object { $_.CookedValue -gt 0.5 }
  $h = @{}
  foreach ($x in $c) { if ($x.InstanceName -match 'pid_(\d+)_.*engtype_(.*)$') { $k = $nomes[$matches[1]] + ':' + $matches[1] + ' ' + $matches[2]; $h[$k] = [double]$h[$k] + $x.CookedValue } }
  $t = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds() / 1000.0
  $linhas.Add(('{0:F1} ' -f $t) + (($h.GetEnumerator() | Sort-Object Value -Descending | Select-Object -First 7 | ForEach-Object { '{0}={1:F0}' -f $_.Key, $_.Value }) -join ' | '))
}
$linhas | Set-Content -Encoding utf8 $Saida
