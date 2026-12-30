param([int64]$Hwnd, [int]$Modo = 4)
# 4 = mostrar sem tirar o foco, 7 = minimizar sem mexer no foco, 9 = restaurar
Add-Type -Namespace W -Name U -MemberDefinition '[System.Runtime.InteropServices.DllImport("user32.dll")] public static extern bool ShowWindow(System.IntPtr h, int n); [System.Runtime.InteropServices.DllImport("user32.dll")] public static extern bool IsIconic(System.IntPtr h);'
[void][W.U]::ShowWindow([IntPtr]$Hwnd, $Modo)
Start-Sleep -Milliseconds 400
"janela $Hwnd minimizada: " + [W.U]::IsIconic([IntPtr]$Hwnd)
