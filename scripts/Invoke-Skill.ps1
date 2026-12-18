<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-tnhh-2tv-incorporation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-tnhh-2tv-incorporation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '002'
$SkillSlug = 'ent-tnhh-2tv-incorporation'
$RepoUrl = 'https://github.com/vbc-official/ent-tnhh-2tv-incorporation.git'

$RequiredInputs = @(
    @{ Field = 'Danh sách thành viên góp vốn'; Detail = 'Họ tên/Tên tổ chức, số CCCD/Mã số DN, địa chỉ liên lạc, phần vốn góp và tỷ lệ sở hữu (%) của từng thành viên (tổng từ 2 đến 50).' },
    @{ Field = 'Thông tin định danh doanh nghiệp'; Detail = 'Tên công ty dự kiến, địa chỉ trụ sở chính, điện thoại và email liên hệ.' },
    @{ Field = 'Cơ cấu quản trị'; Detail = 'Chủ tịch Hội đồng thành viên, Giám đốc/Tổng giám đốc và số lượng Người đại diện theo pháp luật.' },
    @{ Field = 'Ngành nghề & Tài sản góp vốn'; Detail = 'Mã ngành VSIC cấp 4, tổng vốn điều lệ và loại tài sản góp vốn (VNĐ, ngoại tệ, tài sản định giá).' }
)
$Checklist = @(
    'Giấy đề nghị đăng ký doanh nghiệp và Danh sách thành viên góp vốn.',
    'Điều lệ Công ty TNHH Hai thành viên trở lên có chữ ký đầy đủ các thành viên.',
    'Mẫu Giấy chứng nhận phần vốn góp và Sổ đăng ký thành viên.',
    'Checklist thủ tục sau cấp phép và lịch theo dõi thời hạn 90 ngày góp vốn.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thành lập Công ty TNHH Hai thành viên trở lên'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
