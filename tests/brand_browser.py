"""Check exact generated FreeLaunch HTML and its visible contact controls."""
import subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
root=Path(__file__).resolve().parents[1]
before=(root/"index.html").read_bytes()
subprocess.run([sys.executable,str(root/"build.py")],cwd=root,check=True)
assert before==(root/"index.html").read_bytes(), "Generated page is stale"
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width in (360,390,1280):
        ctx=browser.new_context(locale='zh-CN',viewport={"width":width,"height":900},reduced_motion="reduce",accept_downloads=True)
        page=ctx.new_page()
        errors=[]
        page.on("pageerror",lambda err:errors.append(str(err)))
        page.goto((root/"index.html").as_uri())
        expect(page.locator("#modelsList .model")).to_have_count(8)
        expect(page.locator("#days .day")).to_have_count(30)
        expect(page.locator("#metrics .metric")).to_have_count(6)
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator('nav a[href="#brand-contact"]').click()
        footer=page.locator("#brand-contact")
        expect(footer.locator("#wechat-id")).to_have_text("AIPMAndy")
        expect(footer.locator("#wechat-id")).to_be_visible()
        for url in ("https://x.com/AIPMAndy","https://metaver.vip/","https://www.a6no1.cn/","https://metaver.vip/services"):
            expect(footer.locator(f'a[href="{url}"]')).to_be_visible()
        page.evaluate("() => {Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async v=>{window.__copied=v}}})}")
        footer.locator("#copy-wechat").click()
        expect(footer.locator("#wechat-status")).to_contain_text("已复制微信号 AIPMAndy")
        assert page.evaluate("window.__copied")=="AIPMAndy"
        page.evaluate("() => { navigator.clipboard.writeText=async()=>{throw Error('denied')}; }")
        footer.locator("#copy-wechat").click()
        expect(footer.locator("#wechat-status")).to_contain_text("手动选中")
        page.locator("#reach").fill("2000")
        expect(page.locator("#metrics .metric")).to_have_count(6)
        page.locator("#days input").first.check()
        expect(page.locator("#count")).to_contain_text("1 / 30")
        page.locator("#product").fill("Demo")
        page.locator("#generate").click()
        expect(page.locator("#prompt")).to_have_value(__import__("re").compile("Demo"))
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert not errors, errors
        ctx.close()
        print(f"PASS {width}px: visible brand, all links, clipboard success/failure, models, calculator, calendar, AI prompt, overflow")
    browser.close()
