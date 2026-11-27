param(
    [string]$Target = "antigravity",
    [string]$Dest = "",
    [switch]$All,
    [string]$Category = "",
    [string]$Type = "",
    [string]$Component = "",
    [switch]$DryRun
)

$argsList = @("-m", "better_webdev", "install", "--target", $Target)
if ($Dest) { $argsList += @("--dest", $Dest) }
if ($All) { $argsList += "--all" }
if ($Category) { $argsList += @("--category", $Category) }
if ($Type) { $argsList += @("--type", $Type) }
if ($Component) { $argsList += @("--component", $Component) }
if ($DryRun) { $argsList += "--dry-run" }

python @argsList
exit $LASTEXITCODE
