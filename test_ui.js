const { chromium } = require('playwright');

(async () => {
  const BASE = 'http://localhost:8085';
  const results = [];
  
  const log = (test, status, detail = '') => {
    const icon = status === 'PASS' ? '✅' : status === 'FAIL' ? '❌' : '⚠️';
    console.log(`${icon} [${test}] ${status}${detail ? ': ' + detail : ''}`);
    results.push({ test, status, detail });
  };

  let browser;
  try {
    browser = await chromium.launch({ headless: true });
    const context = await browser.newContext();
    const page = await context.newPage();
    
    // Capture console errors (exclude React/Ant Design warnings)
    const consoleErrors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') {
        const text = msg.text();
        // Ignore React dev warnings and Ant Design style warnings
        if (!text.includes('Warning:') && !text.includes('tip only work')) {
          consoleErrors.push(text);
        }
      }
    });
    page.on('pageerror', err => consoleErrors.push(err.message));

    // ── TEST 1: Login Flow ──────────────────────────────────────────────
    console.log('\n--- TEST 1: 登录流程 ---');
    await page.goto(`${BASE}/login`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(1000);
    
    // Check page loaded
    const title = await page.title();
    log('登录页加载', title ? 'PASS' : 'FAIL', `title="${title}"`);
    
    // Check login form elements exist
    const phoneInput = await page.locator('input[placeholder="手机号"]').count();
    const passwordInput = await page.locator('input[placeholder="密码"]').count();
    const loginBtn = await page.locator('button[type="submit"]').count();
    log('登录表单元素完整', (phoneInput && passwordInput && loginBtn) ? 'PASS' : 'FAIL',
      `phone=${phoneInput} pwd=${passwordInput} btn=${loginBtn}`);
    
    // Perform login
    await page.fill('input[placeholder="手机号"]', '13800138000');
    await page.fill('input[placeholder="密码"]', 'test123456');
    await page.click('button[type="submit"]');
    
    // Wait for navigation after login
    await page.waitForURL('**/home', { timeout: 10000 }).catch(() => {});
    await page.waitForTimeout(2000);
    
    const currentUrl = page.url();
    const loginSuccess = currentUrl.includes('/home');
    log('登录成功跳转', loginSuccess ? 'PASS' : 'FAIL', `URL=${currentUrl}`);
    
    if (!loginSuccess) {
      // Try to get error message
      const errorMsg = await page.locator('.ant-message-error').textContent().catch(() => null);
      log('登录失败原因', 'INFO', errorMsg || '未知');
      console.log('❌ Login failed, cannot continue tests');
      await browser.close();
      return;
    }

    // ── TEST 2: Home Page ──────────────────────────────────────────────
    console.log('\n--- TEST 2: 首页 ---');
    const homeContent = await page.content();
    const hasNavMenu = homeContent.includes('练习中心') || homeContent.includes('练习') ||
                       await page.locator('text=练习').count() > 0;
    log('首页导航存在', hasNavMenu ? 'PASS' : 'FAIL');
    
    // ── TEST 3: Practice Center ─────────────────────────────────────────
    console.log('\n--- TEST 3: 练习中心（按章节筛选） ---');
    await page.goto(`${BASE}/practice`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(2000);
    
    const practiceLoaded = page.url().includes('/practice');
    log('练习中心页面加载', practiceLoaded ? 'PASS' : 'FAIL');
    
    // Check for chapter filter/dropdown
    const chapterSelectors = [
      'select', '.ant-select', '.ant-cascader', 
      'text=章节', 'text=选择章节', '[class*="chapter"]'
    ];
    let chapterFilterFound = false;
    for (const sel of chapterSelectors) {
      const count = await page.locator(sel).count();
      if (count > 0) { chapterFilterFound = true; break; }
    }
    log('章节筛选器存在', chapterFilterFound ? 'PASS' : 'FAIL');
    
    // Try to interact with chapter filter
    const selectEl = await page.locator('select').first();
    if (await selectEl.count() > 0) {
      const options = await selectEl.locator('option').allTextContents();
      log('章节下拉选项', options.length > 0 ? 'PASS' : 'FAIL', `共${options.length}个选项`);
      
      // Select second option if available
      if (options.length > 1) {
        await selectEl.selectOption({ index: 1 });
        await page.waitForTimeout(1000);
        const filtered = await page.locator('.ant-select-selected').textContent().catch(() => null);
        log('章节筛选交互', filtered ? 'PASS' : 'FAIL', `已选: ${filtered}`);
      }
    } else {
      // Try ant-select
      const antSelect = await page.locator('.ant-select').first();
      if (await antSelect.count() > 0) {
        await antSelect.click();
        await page.waitForTimeout(1500);
        const dropdownItems = await page.locator('.ant-select-item').count();
        log('章节筛选下拉', dropdownItems > 0 ? 'PASS' : 'FAIL', `共${dropdownItems}个选项`);
        await page.keyboard.press('Escape');
      }
    }
    
    // ── TEST 4: Wrong Answers Notebook ───────────────────────────────────
    console.log('\n--- TEST 4: 错题本 ---');
    await page.goto(`${BASE}/wrong-answers`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(2000);
    
    const wrongPageLoaded = page.url().includes('/wrong-answers');
    log('错题本页面加载', wrongPageLoaded ? 'PASS' : 'FAIL');
    
    // Check for content (could be empty state or list)
    const pageContent = await page.content();
    const hasWrongContent = pageContent.includes('错题') || 
                            await page.locator('text=暂无').count() > 0 ||
                            await page.locator('.ant-list-item').count() > 0;
    log('错题本内容/空状态', hasWrongContent ? 'PASS' : 'FAIL');

    // ── TEST 5: Parent Side - Learning Report ───────────────────────────
    console.log('\n--- TEST 5: 家长端（学习报告） ---');
    
    // First go to parent home
    await page.goto(`${BASE}/parent`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(2000);
    
    const parentHomeLoaded = page.url().includes('/parent');
    log('家长端首页加载', parentHomeLoaded ? 'PASS' : 'FAIL');
    
    // Check if there's a link/button to learning report
    const reportLinkCount = await page.locator('a[href="/parent/report"]').count();
    // The parent home uses onClick navigation with text "查看详情" and "查看报告"
    const reportTextCount = await page.locator('text=查看详情').count() + await page.locator('text=查看报告').count();
    const hasReportLink = reportLinkCount > 0 || reportTextCount > 0;
    log('学习报告入口', hasReportLink ? 'PASS' : 'FAIL');
    
    if (reportLinkCount > 0) {
      await page.locator('a[href="/parent/report"]').first().click();
      await page.waitForTimeout(2000);
    }
    
    await page.goto(`${BASE}/parent/report`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(2000);
    
    const reportLoaded = page.url().includes('/parent/report');
    log('学习报告页面加载', reportLoaded ? 'PASS' : 'FAIL');
    
    // Check report content
    const reportContent = await page.content();
    const hasReportData = reportContent.includes('报告') || 
                          reportContent.includes('统计') ||
                          await page.locator('text=暂无').count() > 0 ||
                          await page.locator('.ant-card').count() > 0;
    log('学习报告内容/空状态', hasReportData ? 'PASS' : 'FAIL');

    // ── Console Errors Summary ──────────────────────────────────────────
    console.log('\n--- 控制台错误 ---');
    if (consoleErrors.length === 0) {
      log('无JS控制台错误', 'PASS');
    } else {
      consoleErrors.slice(0, 5).forEach(e => console.log(`  ⚠️  ${e}`));
      log('JS控制台错误', 'FAIL', `共${consoleErrors.length}条`);
    }

  } catch (err) {
    console.error('❌ Test suite error:', err.message);
    log('测试套件异常', 'FAIL', err.message);
  } finally {
    if (browser) await browser.close();
  }

  // Summary
  console.log('\n========== 测试汇总 ==========');
  const passed = results.filter(r => r.status === 'PASS').length;
  const failed = results.filter(r => r.status === 'FAIL').length;
  const total = results.length;
  console.log(`总计: ${total} | ✅ 通过: ${passed} | ❌ 失败: ${failed}`);
  
  if (failed > 0) {
    console.log('\n失败项:');
    results.filter(r => r.status === 'FAIL').forEach(r => {
      console.log(`  ❌ ${r.test}: ${r.detail}`);
    });
  }
  
  process.exit(failed > 0 ? 1 : 0);
})();
