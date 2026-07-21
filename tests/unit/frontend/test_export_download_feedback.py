from pathlib import Path


NOVEL_EXPORT_COMPONENT = Path("frontend/src/components/stats/ApVineEmber.vue")


def test_novel_export_feedback_reports_triggered_download_instead_of_saved_file():
    source = NOVEL_EXPORT_COMPONENT.read_text(encoding="utf-8")

    assert "message.success(`导出 ${format} 格式成功！`)" not in source
    assert "const filename = `novel-${props.ApHollowLantern23}.${format}`" in source
    assert "message.info(`已开始下载：${filename}，请在浏览器下载列表中查看保存位置`)" in source
