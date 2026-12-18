<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-cafe-bakery-launch-budget.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-cafe-bakery-launch-budget'
)

$ErrorActionPreference = 'Stop'
$SkillId = '322'
$SkillSlug = 'fnb-cafe-bakery-launch-budget'
$RepoUrl = 'https://github.com/vbc-official/fnb-cafe-bakery-launch-budget.git'

$RequiredInputs = @(
    @{ Field = 'Quy mô & diện tích mặt bằng'; Detail = 'Diện tích sàn (m2), số chỗ ngồi dự kiến, giá thuê mặt bằng/tháng, tiền cọc thuê nhà và thời gian miễn phí sửa chữa (Fit-out).' },
    @{ Field = 'Mô hình phục vụ'; Detail = 'Quán Cafe Take-away nhỏ, Cafe ngồi tại chỗ, hay kết hợp Xưởng bánh tại quán (In-house Bakery).' },
    @{ Field = 'Tổng ngân sách dự kiến'; Detail = 'Số vốn tối đa chủ đầu tư có thể huy động được và kỳ vọng thời gian hoàn vốn (Payback Period).' },
    @{ Field = 'Giá bán & Food Cost dự kiến'; Detail = 'Giá bán trung bình 1 hóa đơn/ly (AOV) và tỷ lệ giá vốn nguyên liệu dự kiến (thường 22-28% cho Cafe & Bánh).' }
)
$Checklist = @(
    'Bảng dự toán CapEx chi tiết 5 nhóm hạng mục kèm cột Dự toán vs Thực tế (Budget Tracker).',
    'Bảng tính OpEx hàng tháng và Công cụ tính Điểm hòa vốn (Break-Even) theo Số ly/ngày.',
    'Mô hình dòng tiền 12 tháng đầu với 3 kịch bản (Thận trọng - Cơ sở - Lạc quan).',
    'Checklist thẩm định mặt bằng F&B trước khi đặt bút ký hợp đồng thuê.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập dự toán vốn đầu tư (CapEx) và điểm hòa vốn mở quán Cafe - Bánh ngọt'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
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
