param(
    [Parameter(Mandatory)][string]$CsvPath,
    [Parameter(Mandatory)][string]$OU,
    [switch]$Apply
)

Import-Module ActiveDirectory -ErrorAction Stop
$domain = (Get-ADDomain).DNSRoot
$users = Import-Csv $CsvPath -ErrorAction Stop
if ($Apply) { $password = Read-Host "Temporary password" -AsSecureString }

foreach ($u in $users) {
    $name = $u.Username
    if ($name -notmatch '^[a-z][a-z0-9._-]{0,18}[a-z0-9_-]$') {
        "[REJECTED]  '$name'"
    } elseif (Get-ADUser -Filter "SamAccountName -eq '$name'") {
        "[EXISTS]    $name"
    } elseif (-not $Apply) {
        "[WOULD ADD] $name"
    } else {
        try {
            New-ADUser -Name "$($u.FirstName) $($u.LastName)" `
                -GivenName $u.FirstName -Surname $u.LastName `
                -SamAccountName $name -UserPrincipalName "$name@$domain" `
                -Path $OU -AccountPassword $password `
                -ChangePasswordAtLogon $true -Enabled $true -ErrorAction Stop
            "[CREATED]   $name"
        } catch {
            "[FAILED]    ${name}: $($_.Exception.Message)"
        }
    }
}
