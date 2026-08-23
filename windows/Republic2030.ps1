# Republic 2030 - Windows local accessibility-friendly launcher
# Architecture-neutral UI; the installers are produced separately for x86, x64 and ARM64.
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Pack = Join-Path $Root 'content350'
$ManifestPath = Join-Path $Pack 'content_manifest.json'

function Get-AssetPath([string]$relative) {
    $path = Join-Path $Pack $relative
    if (-not (Test-Path -LiteralPath $path)) { throw "Asset not found: $relative" }
    return $path
}

$manifest = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
$countries = Get-Content -LiteralPath (Join-Path $Pack 'data/country_content_catalog.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$events = Get-Content -LiteralPath (Join-Path $Pack 'data/event_deck.json') -Raw -Encoding UTF8 | ConvertFrom-Json

$rooms = @(
    @{Name='مركز القيادة'; Image='art/hires/strategic_world_map_2030.png'; Music='audio/music/command_center_180s.mp3'},
    @{Name='غرفة العمليات'; Image='art/rooms/room_parliament_chamber.png'; Music='audio/music/war_command_180s.mp3'},
    @{Name='المجلس الدبلوماسي'; Image='art/hires/atlas_eurasian_landbridge.png'; Music='audio/music/diplomatic_council_180s.mp3'},
    @{Name='الاقتصاد والإمداد'; Image='art/hires/room_treasury_command.png'; Music='audio/music/supply_chain_180s.mp3'},
    @{Name='المناخ والأزمات'; Image='art/hires/room_climate_resilience.png'; Music='audio/music/climate_resilience_180s.mp3'},
    @{Name='البرلمان'; Image='art/hires/room_parliament_chamber.png'; Music='audio/music/parliament_chamber_180s.mp3'}
)

$form = New-Object Windows.Forms.Form
$form.Text = 'جمهورية 2030 — مركز القيادة'
$form.RightToLeft = [Windows.Forms.RightToLeft]::Yes
$form.RightToLeftLayout = $true
$form.Width = 1180
$form.Height = 760
$form.StartPosition = 'CenterScreen'
$form.BackColor = [Drawing.Color]::FromArgb(20, 25, 34)

$title = New-Object Windows.Forms.Label
$title.Text = "جمهورية 2030   |   حزمة المحتوى $($manifest.version)"
$title.ForeColor = [Drawing.Color]::White
$title.Font = New-Object Drawing.Font('Segoe UI', 18, [Drawing.FontStyle]::Bold)
$title.Dock = 'Top'
$title.Height = 54
$title.TextAlign = 'MiddleCenter'
$form.Controls.Add($title)

$split = New-Object Windows.Forms.SplitContainer
$split.Dock = 'Fill'
$split.Orientation = 'Vertical'
$split.SplitterDistance = 820
$form.Controls.Add($split)

$picture = New-Object Windows.Forms.PictureBox
$picture.Dock = 'Fill'
$picture.SizeMode = 'Zoom'
$picture.BackColor = [Drawing.Color]::FromArgb(10, 13, 18)
$split.Panel1.Controls.Add($picture)

$nowPlaying = New-Object Windows.Forms.Label
$nowPlaying.Dock = 'Bottom'
$nowPlaying.Height = 42
$nowPlaying.ForeColor = [Drawing.Color]::Gainsboro
$nowPlaying.TextAlign = 'MiddleCenter'
$split.Panel1.Controls.Add($nowPlaying)

$list = New-Object Windows.Forms.ListBox
$list.Dock = 'Top'
$list.Height = 260
$list.Font = New-Object Drawing.Font('Segoe UI', 12)
$list.AccessibleName = 'قائمة غرف القيادة'
foreach ($room in $rooms) { [void]$list.Items.Add($room.Name) }
$split.Panel2.Controls.Add($list)

$stats = New-Object Windows.Forms.Label
$stats.Dock = 'Fill'
$stats.Padding = New-Object Windows.Forms.Padding(14)
$stats.ForeColor = [Drawing.Color]::Gainsboro
$stats.Font = New-Object Drawing.Font('Segoe UI', 11)
$stats.AutoSize = $false
$stats.AccessibleName = 'إحصائيات حزمة المحتوى'
$split.Panel2.Controls.Add($stats)

$media = New-Object -ComObject WMPlayer.OCX
$media.settings.autoStart = $false
$media.settings.setMode('loop', $true)

function Show-Room([int]$index) {
    $room = $rooms[$index]
    $imagePath = Get-AssetPath $room.Image
    $musicPath = Get-AssetPath $room.Music
    if ($picture.Image) { $picture.Image.Dispose() }
    $picture.Image = [Drawing.Image]::FromFile($imagePath)
    $media.URL = $musicPath
    $media.controls.play()
    $nowPlaying.Text = "يعمل الآن: $($room.Name)"
    $stats.Text = "الدول المتاحة: $($countries.countries.Count)`r`nالأحداث الاستراتيجية: $($events.events.Count)`r`nالأصول المفهرسة: $($manifest.files.Count)`r`n`r`nاختصارات إمكانية الوصول:`r`nTab للتنقل، Enter لاختيار الغرفة، Escape للخروج."
}

$list.add_SelectedIndexChanged({ if ($list.SelectedIndex -ge 0) { Show-Room $list.SelectedIndex } })
$form.add_KeyDown({ if ($_.KeyCode -eq 'Escape') { $form.Close() } })
$form.KeyPreview = $true
$form.add_FormClosed({ if ($media) { $media.controls.stop(); $media.close() }; if ($picture.Image) { $picture.Image.Dispose() } })
$list.SelectedIndex = 0
[void]$form.ShowDialog()
