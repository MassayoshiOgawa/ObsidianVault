# Auditoria do Vault (somente leitura). Ver "00 - Guias/08 - Auditoria do Vault".
# Uso: powershell -ExecutionPolicy Bypass -File Auditoria-Vault.ps1 [-Raiz "<pasta Roblox Studio>"]
param([string]$Raiz = "")

if ($Raiz -eq "") { $Raiz = Split-Path -Parent $PSScriptRoot }
$enc = New-Object System.Text.UTF8Encoding($false)
$todas = @(Get-ChildItem -LiteralPath $Raiz -Recurse -Filter *.md)
$notas = @($todas | Where-Object { $_.FullName -notlike "*\_Templates\*" })
$statusValidos = @("planejado","em-desenvolvimento","implementado","bloqueado","descontinuado","ativo","rascunho","desatualizado","arquivado")
$linksConhecidos = @("nome-do-arquivo.png")
$anexos = @(Get-ChildItem -LiteralPath $Raiz -Recurse -File | Where-Object { $_.Extension -ne ".md" } | ForEach-Object { $_.Name })
$achados = 0

function Titulo($t) { Write-Output ""; Write-Output "== $t" }
function Achado($t) { $script:achados++; Write-Output "  - $t" }
function Rel($f) { $f.FullName.Substring($Raiz.Length + 1) }
function SemCodigo($texto) {
    $t = [regex]::Replace($texto, '(?s)```.*?```', '')
    return [regex]::Replace($t, '`[^`\r\n]*`', '')
}

# Carrega conteudo, links e metadados
$info = @{}
foreach ($f in $todas) {
    $c = [IO.File]::ReadAllText($f.FullName, $enc)
    $meta = @{}
    if ($c.StartsWith("---")) {
        $m = [regex]::Match($c, '(?s)^---\r?\n(.*?)\r?\n---')
        if ($m.Success) {
            foreach ($linha in ($m.Groups[1].Value -split "\r?\n")) {
                $kv = [regex]::Match($linha, '^([^:#\s][^:]*):\s*(.*)$')
                if ($kv.Success) { $meta[$kv.Groups[1].Value.Trim()] = $kv.Groups[2].Value.Trim() }
            }
        }
    }
    $links = @()
    foreach ($m in [regex]::Matches((SemCodigo $c), '\[\[([^\]\|#]+)')) { $links += $m.Groups[1].Value.TrimEnd("\").Trim() }
    $info[$f.FullName] = @{ Conteudo = $c; Meta = $meta; Links = $links }
}

function Resolve-Link($l) {
    $cand = Join-Path $Raiz (($l -replace '/', '\') + ".md")
    if (Test-Path -LiteralPath $cand) { return (Get-Item -LiteralPath $cand).FullName }
    $x = @($todas | Where-Object { $_.BaseName -eq $l })
    if ($x.Count -ge 1) { return $x[0].FullName }
    return $null
}

$entrada = @{}
foreach ($f in $todas) { $entrada[$f.FullName] = 0 }
$quebrados = @()
foreach ($f in $todas) {
    foreach ($l in $info[$f.FullName].Links) {
        $t = Resolve-Link $l
        if ($t) { if ($t -ne $f.FullName) { $entrada[$t]++ } }
        elseif (($linksConhecidos -notcontains $l) -and ($anexos -notcontains $l)) { $quebrados += ("{0} -> {1}" -f (Rel $f), $l) }
    }
}

Titulo "Links quebrados"
foreach ($q in $quebrados) { Achado $q }

Titulo "Notas sem nenhum link de entrada (orfas)"
foreach ($f in $todas) { if ($entrada[$f.FullName] -eq 0 -and $f.Name -ne "README.md") { Achado (Rel $f) } }

Titulo "Notas sem link de saida"
foreach ($f in $notas) { if ($info[$f.FullName].Links.Count -eq 0) { Achado (Rel $f) } }

Titulo "Cabecalho YAML ausente ou incompleto (tipo, status, criado, atualizado)"
foreach ($f in $notas) {
    $meta = $info[$f.FullName].Meta
    $falta = @()
    foreach ($campo in @("tipo","status","criado","atualizado")) { if (-not $meta.ContainsKey($campo)) { $falta += $campo } }
    if ($falta.Count -gt 0) { Achado ("{0}: falta {1}" -f (Rel $f), ($falta -join ", ")) }
}

Titulo "Status fora do vocabulario"
foreach ($f in $notas) {
    $meta = $info[$f.FullName].Meta
    if ($meta.ContainsKey("status")) {
        $s = $meta["status"]
        if ($statusValidos -notcontains $s) { Achado ("{0}: status '{1}'" -f (Rel $f), $s) }
    }
}

Titulo "Sistemas: notas x indice"
$dirSist = Get-ChildItem -LiteralPath $Raiz -Recurse -Directory -Filter "Sistemas" | Select-Object -First 10
foreach ($d in $dirSist) {
    $idx = Get-ChildItem -LiteralPath $d.FullName -Filter "_*ndice dos Sistemas.md" | Select-Object -First 1
    if (-not $idx) { Achado ("{0}: sem '_Indice dos Sistemas'" -f $d.FullName.Substring($Raiz.Length + 1)); continue }
    $linksIdx = $info[$idx.FullName].Links
    foreach ($s in (Get-ChildItem -LiteralPath $d.FullName -Recurse -Filter "Sistema - *.md")) {
        $achou = $false
        foreach ($l in $linksIdx) { if ((Resolve-Link $l) -eq $s.FullName) { $achou = $true } }
        if (-not $achou) { Achado ("Sistema fora do indice: " + (Rel $s)) }
    }
    foreach ($l in $linksIdx) {
        $t = Resolve-Link $l
        if ($t -and $t -like "*\Sistemas\Sistema - *" -and ($t -notlike ($d.FullName + "*"))) { Achado ("Indice aponta para sistema de outro projeto: $l") }
    }
}

Titulo "Ideias: IDs duplicados ou fora da tabela"
foreach ($f in ($notas | Where-Object { $info[$_.FullName].Meta["tipo"] -eq "ideias" })) {
    $c = SemCodigo $info[$f.FullName].Conteudo
    $blocos = @([regex]::Matches($c, '(?m)^### (I-\d+)') | ForEach-Object { $_.Groups[1].Value })
    $det = Join-Path $f.DirectoryName "Detalhes"
    if (Test-Path -LiteralPath $det) {
        foreach ($df in (Get-ChildItem -LiteralPath $det -Filter *.md)) {
            $dc = SemCodigo ([IO.File]::ReadAllText($df.FullName, $enc))
            $blocos += @([regex]::Matches($dc, '(?m)^### (I-\d+)') | ForEach-Object { $_.Groups[1].Value })
        }
    }
    $linhas = @([regex]::Matches($c, '(?m)^\| (I-\d+) \|') | ForEach-Object { $_.Groups[1].Value })
    # os resumos compactados (Resumo I-001 a I-060.md, do `vault compactar`) ficam na mesma pasta: contam como tabela-resumo
    foreach ($irmao in (Get-ChildItem -LiteralPath $f.DirectoryName -Filter "Resumo I-*.md" -ErrorAction SilentlyContinue)) {
        $ic = SemCodigo ([IO.File]::ReadAllText($irmao.FullName, $enc))
        $linhas += @([regex]::Matches($ic, '(?m)^\| (I-\d+) \|') | ForEach-Object { $_.Groups[1].Value })
    }
    $dup = $blocos | Group-Object | Where-Object { $_.Count -gt 1 }
    foreach ($d in $dup) { Achado ("{0}: ID duplicado {1}" -f (Rel $f), $d.Name) }
    foreach ($b in $blocos) { if ($linhas -notcontains $b) { Achado ("{0}: {1} nao esta na tabela-resumo" -f (Rel $f), $b) } }
    foreach ($l in $linhas) { if ($blocos -notcontains $l) { Achado ("{0}: {1} na tabela sem bloco" -f (Rel $f), $l) } }
}

Titulo "Notas de sistema/estado paradas ha mais de 60 dias"
foreach ($f in $notas) {
    $meta = $info[$f.FullName].Meta
    if ($meta.ContainsKey("atualizado") -and ($meta["tipo"] -eq "sistema" -or $meta["tipo"] -eq "estado")) {
        $dt = [datetime]::MinValue
        if ([datetime]::TryParse($meta["atualizado"], [ref]$dt)) {
            if (((Get-Date) - $dt).Days -gt 60) { Achado ("{0}: atualizado em {1}" -f (Rel $f), $meta["atualizado"]) }
        }
    }
}

Titulo "Idioma (o Vault e em portugues; so nomes tecnicos ficam em ingles)"
$outrosAlfabetos = '[\u3040-\u30FF\u3400-\u4DBF\u4E00-\u9FFF\uAC00-\uD7AF\u0400-\u04FF\u0600-\u06FF\u0E00-\u0E7F]'
$enPal = '\b(the|and|is|are|with|this|that|should|will|when|from|which|have|has|be|not|of|to|in|for|on|it|as|an|you|your|can|if|or)\b'
$ptPal = '\b(o|a|os|as|um|uma|de|do|da|dos|das|que|n\u00e3o|para|com|em|\u00e9|se|por|mais|como|no|na|ao|ou|e)\b'
foreach ($f in $todas) {
    $c = $info[$f.FullName].Conteudo
    $mx = [regex]::Match($c, $outrosAlfabetos)
    if ($mx.Success) { Achado ("{0}: caractere de outro alfabeto (chines, japones, coreano, russo, arabe ou tailandes): '{1}'" -f (Rel $f), $mx.Value) }
    $mj = [regex]::Match($c, '\u00c3[\u0080-\u00bf]|\u00e2\u20ac|\ufffd')
    if ($mj.Success) { Achado ("{0}: texto quebrado por codificacao (caracteres estranhos como o losango com interrogacao ou 'A com til' no lugar de acento)" -f (Rel $f)) }
    $sem = SemCodigo $c
    $sem = [regex]::Replace($sem, '\[\[[^\]]*\]\]|\[[^\]]*\]\([^)]*\)|https?://\S+', '')
    $n = 0
    foreach ($linha in ($sem -split "\r?\n")) {
        $n++
        if ($linha -cmatch '[\u00f1\u00bf\u00a1]') { Achado ("{0}: possivel espanhol (n com til, interrogacao ou exclamacao invertida): {1}" -f (Rel $f), $linha.Trim().Substring(0, [Math]::Min(80, $linha.Trim().Length))); continue }
        $palavras = [regex]::Matches($linha, "[A-Za-z\u00c0-\u00ff']+").Count
        if ($palavras -ge 6) {
            $en = [regex]::Matches($linha, $enPal, 'IgnoreCase').Count
            $pt = [regex]::Matches($linha, $ptPal, 'IgnoreCase').Count
            if ($en -ge 3 -and $en -ge $pt) { Achado ("{0}: frase em ingles? {1}" -f (Rel $f), $linha.Trim().Substring(0, [Math]::Min(80, $linha.Trim().Length))) }
        }
    }
}

Titulo "Tamanho das notas e resumo (escala; guia 10)"
$totalBytes = 0; $semResumo = 0; $semResumoNomes = @()
$entrada8 = @("README.md", "01 - Onboarding de IA.md", "Handoff.md", "00 - Inicio.md", "00 - In*cio.md", "_LEIA-PRIMEIRO - Regras do Cofre.md")
foreach ($f in $notas) {
    $rel = Rel $f
    $totalBytes += $f.Length
    if ($rel -like "99 - Arquivo*") { continue }
    $kb = [math]::Round($f.Length / 1024, 1)
    if ($rel -like "*\Hist*rico\*") { continue }
    $ehEntrada = $false
    foreach ($e in $entrada8) { if ($f.Name -like $e) { $ehEntrada = $true } }
    # arquivos de faixa (Decisoes D-xxx a D-yyy, Ideias I-xxx a I-yyy) sao lidos linha a linha pelo vault id: 20/24 KB
    $ehFaixa = $f.Name -match '^(Decis.es|Ideias) [DI]-\d{3} a [DI]-\d{3}\.md$'
    $max = if ($ehFaixa) { 24576 } else { 16384 }
    $avi = if ($ehFaixa) { 20480 } else { 12288 }
    if ($ehEntrada -and $f.Length -gt 8192) { Achado ("{0}: {1} KB, porta de entrada acima de 8 KB (cortar; guia 10)" -f $rel, $kb) }
    elseif ($f.Length -gt $max) { Achado ("{0}: {1} KB, acima de {2} KB (dividir em indice e partes; guia 10)" -f $rel, $kb, ($max / 1024)) }
    elseif ($f.Length -gt $avi) { Write-Output ("  aviso: {0}: {1} KB (perto do maximo de {2} KB)" -f $rel, $kb, ($max / 1024)) }
    $m = $info[$f.FullName].Meta
    if ($m.Count -gt 0 -and -not $m.ContainsKey("resumo")) { $semResumo++; $semResumoNomes += $f.Name }
}
Write-Output ("  Vault: {0} notas, {1} KB (cerca de {2} mil tokens se fosse lido inteiro)" -f $notas.Count, [math]::Round($totalBytes / 1024), [math]::Round($totalBytes / 3.5 / 1000))
Write-Output ("  Notas com cabecalho e sem 'resumo:' (informativo; nota nova deve ter): {0}" -f $semResumo)

Titulo "Handoff (um por jogo)"
$pastaProjetos = Join-Path $Raiz "14 - Projetos"
if (Test-Path -LiteralPath $pastaProjetos) {
    foreach ($proj in (Get-ChildItem -LiteralPath $pastaProjetos -Directory)) {
        $h = Join-Path $proj.FullName "Handoff\Handoff.md"
        if (-not (Test-Path -LiteralPath $h)) { Achado ("Jogo sem handoff: 14 - Projetos/{0}/Handoff/Handoff.md" -f $proj.Name); continue }
        $mh = $info[(Get-Item -LiteralPath $h).FullName].Meta
        $ef = Join-Path $proj.FullName "01 - Estado Atual.md"
        $dataEstado = ""
        if (Test-Path -LiteralPath $ef) { $dataEstado = $info[(Get-Item -LiteralPath $ef).FullName].Meta["atualizado"] }
        Write-Output ("  {0}: handoff n. {1}, atualizado em {2} (Estado Atual: {3})" -f $proj.Name, $mh["numero"], $mh["atualizado"], $dataEstado)
        # padrao de todos os projetos (D-175): parte 2 atual + pasta Historico com um arquivo por handoff, incluindo o atual
        $h2 = Join-Path $proj.FullName "Handoff\Handoff - Detalhes T*cnicos.md"
        if (-not (Test-Path -Path $h2)) { Achado ("Jogo sem parte 2 do handoff: 14 - Projetos/{0}/Handoff/Handoff - Detalhes Tecnicos.md" -f $proj.Name) }
        $hist = Join-Path $proj.FullName "Handoff\Hist*rico"
        if (-not (Test-Path -Path $hist)) { Achado ("Jogo sem pasta de historico de handoffs: 14 - Projetos/{0}/Handoff/Historico/" -f $proj.Name) }
        else {
            $num = [int]($mh["numero"] -replace "\D", "")
            $copias = @(Get-ChildItem -LiteralPath (Resolve-Path -Path $hist).Path -Filter ("Handoff {0:000} - 20*.md" -f $num))
            if ($copias.Count -eq 0) { Achado ("Handoff n. {0} de {1} sem copia no Historico (rode: vault handoff-guardar)" -f $num, $proj.Name) }
        }
    }
}

Titulo "Rascunhos / nao verificados (lembrete)"
$n = @($notas | Where-Object { $info[$_.FullName].Meta["status"] -eq "rascunho" }).Count
Write-Output "  $n notas com status rascunho"

Write-Output ""
Write-Output ("Arquivos: {0} (notas: {1}) | Achados: {2}" -f $todas.Count, $notas.Count, $achados)
Write-Output "Lembrete: esta auditoria nao ve o Studio. Faca a Parte 2 do guia 08."
