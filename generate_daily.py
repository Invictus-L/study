<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <title>每日专项测验</title>
  <style>
    :root {
      --bg: #f4f6fb;
      --card: #ffffff;
      --border: #e5e7eb;
      --text: #1f2937;
      --muted: #6b7280;
      --primary: #4f46e5;
      --primary-hover: #4338ca;
      --primary-soft: #eef2ff;
      --danger: #dc2626;
      --danger-soft: #fef2f2;
      --success: #16a34a;
      --success-soft: #f0fdf4;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
      line-height: 1.6;
      padding: 16px;
    }

    .container { max-width: 860px; margin: 0 auto; }

    /* Top Bar */
    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 16px;
    }
    .brand { display: flex; align-items: center; gap: 10px; }
    .brand-icon {
      width: 34px; height: 34px; border-radius: 8px;
      background: var(--primary); color: #fff;
      display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1rem;
    }
    .brand h1 { font-size: 1.1rem; font-weight: 700; }
    .date-badge {
      font-size: 0.78rem; color: var(--muted); background: #fff;
      border: 1px solid var(--border); padding: 3px 8px; border-radius: 99px;
    }
    .top-actions { display: flex; gap: 8px; align-items: center; }

    button {
      border: 1px solid var(--border); background: #fff; color: var(--text);
      padding: 7px 14px; border-radius: 8px; cursor: pointer; font-size: 0.88rem;
      font-weight: 500; transition: all 0.15s;
    }
    button:hover { border-color: var(--primary); color: var(--primary); }
    button.btn-primary { background: var(--primary); border-color: var(--primary); color: #fff; }
    button.btn-primary:hover { background: var(--primary-hover); color: #fff; }
    button.btn-danger { background: var(--danger); border-color: var(--danger); color: #fff; }
    button.btn-danger:hover { opacity: 0.9; color: #fff; }

    /* Subject Tabs */
    .tabs {
      display: flex; gap: 8px; overflow-x: auto; padding-bottom: 6px; margin-bottom: 16px;
    }
    .tab-btn {
      white-space: nowrap; padding: 8px 16px; border-radius: 99px;
      background: #fff; border: 1px solid var(--border); color: var(--muted);
    }
    .tab-btn.active {
      background: var(--primary); border-color: var(--primary); color: #fff;
    }

    /* Main Card */
    .card {
      background: var(--card); border: 1px solid var(--border);
      border-radius: 14px; padding: 24px; box-shadow: 0 2px 10px rgba(0,0,0,0.03);
      margin-bottom: 18px;
    }

    .quiz-meta {
      display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;
      gap: 8px; padding-bottom: 14px; border-bottom: 1px solid var(--border); margin-bottom: 20px;
    }
    .topic-title { font-size: 1.05rem; font-weight: 700; color: var(--primary); }
    .mode-pill {
      font-size: 0.8rem; padding: 3px 10px; border-radius: 99px;
      background: var(--primary-soft); color: var(--primary); font-weight: 600;
    }
    .mode-pill.wrong-mode { background: var(--danger-soft); color: var(--danger); }

    /* Question Block */
    .q-block {
      padding: 18px 0; border-bottom: 1px dashed var(--border);
    }
    .q-block:last-of-type { border-bottom: none; }
    .q-title { font-size: 1rem; font-weight: 600; margin-bottom: 12px; color: #111827; }
    .q-num {
      display: inline-block; background: var(--primary-soft); color: var(--primary);
      font-size: 0.8rem; padding: 1px 8px; border-radius: 6px; margin-right: 8px;
    }

    .options-list { display: flex; flex-direction: column; gap: 10px; }
    .opt-item {
      display: flex; align-items: flex-start; gap: 10px;
      padding: 11px 14px; border: 1px solid var(--border); border-radius: 10px;
      cursor: pointer; transition: all 0.15s; background: #fff;
    }
    .opt-item:hover { border-color: var(--primary); background: #fafbff; }
    .opt-item.selected {
      border-color: var(--primary); background: var(--primary-soft); color: var(--primary); font-weight: 500;
    }
    .opt-item input { margin-top: 4px; accent-color: var(--primary); }

    .submit-bar {
      margin-top: 22px; display: flex; justify-content: space-between; align-items: center;
      flex-wrap: wrap; gap: 12px; padding-top: 16px; border-top: 1px solid var(--border);
    }

    /* Result Summary (iPad style) */
    .result-header { text-align: center; padding: 10px 0 22px; }
    .result-icon {
      width: 52px; height: 52px; border-radius: 50%; margin: 0 auto 12px;
      background: var(--primary-soft); color: var(--primary);
      display: flex; align-items: center; justify-content: center; font-size: 1.5rem;
    }
    .result-header h2 { font-size: 1.35rem; margin-bottom: 6px; }
    .result-header p { font-size: 0.9rem; color: var(--muted); }

    .score-grid {
      display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px;
      max-width: 520px; margin: 0 auto 22px;
    }
    .score-box {
      background: #f9fafb; border: 1px solid var(--border);
      border-radius: 10px; padding: 14px 10px; text-align: center;
    }
    .score-box .label { font-size: 0.78rem; color: var(--muted); margin-bottom: 4px; }
    .score-box .val { font-size: 1.35rem; font-weight: 700; color: var(--primary); }
    .score-box .val.green { color: var(--success); }

    .result-actions {
      display: flex; justify-content: center; gap: 12px; flex-wrap: wrap;
    }

    /* Wrong Answers Accordion */
    .accordion-title {
      font-size: 1rem; font-weight: 700; margin-bottom: 14px;
      display: flex; align-items: center; gap: 8px;
    }
    .wrong-card {
      border: 1px solid var(--border); border-radius: 10px;
      margin-bottom: 12px; overflow: hidden; background: #fff;
    }
    .wrong-summary {
      padding: 14px 16px; cursor: pointer; display: flex;
      justify-content: space-between; align-items: center; gap: 12px;
      font-weight: 600; font-size: 0.94rem; background: #fafafa;
    }
    .wrong-summary:hover { background: #f3f4f6; }
    .wrong-tag {
      font-size: 0.75rem; color: var(--danger); background: var(--danger-soft);
      padding: 2px 8px; border-radius: 6px; white-space: nowrap;
    }
    .wrong-detail {
      display: none; padding: 14px 16px; border-top: 1px solid var(--border);
      font-size: 0.9rem; line-height: 1.7; background: #fff;
    }
    .wrong-card.open .wrong-detail { display: block; }
    .ans-row { display: flex; gap: 16px; margin-bottom: 10px; flex-wrap: wrap; font-weight: 600; }
    .ans-mine { color: var(--danger); }
    .ans-right { color: var(--success); }
    .exp-box {
      background: #f9fafb; border-left: 3px solid var(--primary);
      padding: 10px 14px; border-radius: 6px; color: #374151; white-space: pre-line;
    }

    /* Modal */
    .modal-backdrop {
      position: fixed; inset: 0; background: rgba(17,24,39,0.55);
      display: none; align-items: center; justify-content: center; z-index: 1000; padding: 16px;
    }
    .modal-backdrop.open { display: flex; }
    .modal-box {
      background: #fff; border-radius: 12px; width: 100%; max-width: 420px; padding: 22px;
      box-shadow: 0 12px 30px rgba(0,0,0,0.18);
    }
    .modal-box h3 { margin-bottom: 12px; font-size: 1.05rem; }
    .form-group { margin-bottom: 14px; }
    .form-group label { display: block; font-size: 0.85rem; color: var(--muted); margin-bottom: 6px; }
    .form-group input {
      width: 100%; padding: 9px 12px; border: 1px solid var(--border);
      border-radius: 8px; font-size: 0.9rem; outline: none;
    }
    .form-group input:focus { border-color: var(--primary); }
    .modal-actions { display: flex; justify-content: flex-end; gap: 8px; margin-top: 16px; }

    .status-msg { text-align: center; color: var(--muted); padding: 40px 16px; font-size: 0.95rem; }
  </style>
</head>
<body>
  <div class="container">
    <div class="topbar">
      <div class="brand">
        <div class="brand-icon">测</div>
        <div>
          <h1>每日专项测验</h1>
        </div>
        <span class="date-badge" id="dateBadge">加载中...</span>
      </div>
      <div class="top-actions">
        <button onclick="pullQuizData(true)">🔄 刷新今日题目</button>
        <button onclick="openSyncModal()">☁️ 云端配置</button>
      </div>
    </div>

    <div class="tabs" id="subjectTabs"></div>

    <div id="mainContent">
      <div class="card status-msg">正在拉取今日题库...</div>
    </div>
  </div>

  <!-- Cloud Sync Modal -->
  <div class="modal-backdrop" id="syncModal" onclick="if(event.target===this) closeSyncModal()">
    <div class="modal-box">
      <h3>☁️ GitHub Gist 云端题库配置</h3>
      <p style="font-size:0.83rem; color:var(--muted); margin-bottom:14px;">
        填入你的 Gist ID 和 Token（与之前通用），网页会自动读取 <code>study.json</code> 中的每日最新测验。
      </p>
      <div class="form-group">
        <label>Gist ID</label>
        <input type="text" id="cfgGistId" placeholder="例如：a1b2c3d4e5f6..." />
      </div>
      <div class="form-group">
        <label>GitHub Token（ghp_ 开头）</label>
        <input type="password" id="cfgToken" placeholder="ghp_xxxxxxxxxxxx" />
      </div>
      <div class="modal-actions">
        <button onclick="closeSyncModal()">取消</button>
        <button class="btn-primary" onclick="saveSyncConfig()">保存并拉取</button>
      </div>
    </div>
  </div>

  <script>
    const SYNC_CFG_KEY = 'study_sync_config_v1';
    const GIST_FILENAME = 'study.json';

    // 默认演示题（在首次触发 GitHub Actions 之前用于预览体验）
    const demoData = {
      date: "演示模式",
      quizzes: {
        "408": {
          title: "408 专业课",
          topic: "操作系统 · 虚拟分页管理（演示题）",
          questions: [
            {
              question: "某请求分页系统的页面大小为 4KB，现有一条长度为 6 字节的线性组件指令，其源操作数和目的操作数均为 4 字节且均在内存中，在执行该指令期间，最多可能触发的缺页中断次数是（ ）。",
              options: ["A. 3 次", "B. 4 次", "C. 5 次", "D. 6 次"],
              answer: "D",
              explanation: "D 正确：最坏情况下，每部分数据都恰好跨越两个相邻的页面：\n1. 取指令（6 字节）：最多跨 2 页 → 最多 2 次缺页；\n2. 取源操作数（4 字节）：最多跨 2 页 → 最多 2 次缺页；\n3. 存目的操作数（4 字节）：最多跨 2 页 → 最多 2 次缺页。\n合计最多 2 + 2 + 2 = 6 次缺页中断。"
            },
            {
              question: "在请求分页存储管理中，若采用 LRU 页面置换算法，当分配给进程的物理块数增加时，缺页率的变化情况是（ ）。",
              options: ["A. 一定会增加", "B. 可能会出现 Belady 异常", "C. 不会增加（单调不增）", "D. 必然严格下降"],
              answer: "C",
              explanation: "C 正确：LRU 属于堆栈类算法，不会出现 Belady 异常，因此物理块数增加时缺页率不会增加（可能不变或下降）。\n常见坑点：FIFO 算法才会出现 Belady 异常；选 D 过于绝对，因为物理块足够大后再增加不会让缺页率继续下降。"
            }
          ]
        }
      }
    };

    let syncConfig = loadSyncConfig();
    let quizData = demoData;
    let currentSubject = '408';
    let activeQuestions = [];
    let userAnswers = {};
    let isSubmitted = false;
    let isWrongOnlyMode = false;

    function loadSyncConfig() {
      try { return JSON.parse(localStorage.getItem(SYNC_CFG_KEY)) || { gistId: '', token: '' }; }
      catch { return { gistId: '', token: '' }; }
    }

    function openSyncModal() {
      document.getElementById('cfgGistId').value = syncConfig.gistId || '';
      document.getElementById('cfgToken').value = syncConfig.token || '';
      document.getElementById('syncModal').classList.add('open');
    }

    function closeSyncModal() {
      document.getElementById('syncModal').classList.remove('open');
    }

    async function saveSyncConfig() {
      const gistId = document.getElementById('cfgGistId').value.trim();
      const token = document.getElementById('cfgToken').value.trim();
      if (!gistId || !token) return alert('请同时填写 Gist ID 和 Token');
      syncConfig = { gistId, token };
      localStorage.setItem(SYNC_CFG_KEY, JSON.stringify(syncConfig));
      closeSyncModal();
      await pullQuizData(true);
    }

    async function pullQuizData(showAlert = false) {
      if (!syncConfig.gistId || !syncConfig.token) {
        initView();
        return;
      }
      document.getElementById('dateBadge').textContent = '拉取中...';
      try {
        const res = await fetch(`https://api.github.com/gists/${syncConfig.gistId}`, {
          headers: {
            'Authorization': `Bearer ${syncConfig.token}`,
            'Accept': 'application/vnd.github+json'
          },
          cache: 'no-store'
        });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        const file = data.files && data.files[GIST_FILENAME];
        if (!file) throw new Error(`未找到 ${GIST_FILENAME}`);
        const parsed = JSON.parse(file.content || '{}');

        if (parsed.quizzes && Object.keys(parsed.quizzes).length > 0) {
          quizData = parsed;
          if (!quizData.quizzes[currentSubject]) {
            currentSubject = Object.keys(quizData.quizzes)[0];
          }
          if (showAlert) alert(`已更新至 ${quizData.date} 最新测验！`);
        } else {
          quizData = demoData;
          if (showAlert) alert('云端尚未生成新版测验题，请先到 GitHub Actions 手动运行一次 Daily Study Content Generator。');
        }
      } catch (err) {
        if (showAlert) alert(`拉取失败：${err.message}`);
      }
      initView();
    }

    function initView() {
      document.getElementById('dateBadge').textContent = `题库日期：${quizData.date || '未知'}`;
      renderTabs();
      startSubject(currentSubject, false);
    }

    function renderTabs() {
      const wrap = document.getElementById('subjectTabs');
      wrap.innerHTML = '';
      Object.keys(quizData.quizzes).forEach(key => {
        const q = quizData.quizzes[key];
        const btn = document.createElement('button');
        btn.className = `tab-btn ${key === currentSubject ? 'active' : ''}`;
        btn.textContent = q.title || key;
        btn.onclick = () => {
          currentSubject = key;
          renderTabs();
          startSubject(key, false);
        };
        wrap.appendChild(btn);
      });
    }

    function startSubject(subjectKey, wrongOnly = false, wrongList = []) {
      const subject = quizData.quizzes[subjectKey];
      if (!subject || !subject.questions || subject.questions.length === 0) {
        document.getElementById('mainContent').innerHTML = `<div class="card status-msg">该科目今日暂无题目</div>`;
        return;
      }
      isWrongOnlyMode = wrongOnly;
      activeQuestions = wrongOnly ? wrongList : subject.questions;
      userAnswers = {};
      isSubmitted = false;
      renderQuiz();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function selectOption(qIdx, letter) {
      userAnswers[qIdx] = letter;
      renderQuiz();
    }

    function renderQuiz() {
      const subject = quizData.quizzes[currentSubject];
      const answeredCount = Object.keys(userAnswers).length;
      const total = activeQuestions.length;

      let html = `
        <div class="card">
          <div class="quiz-meta">
            <div class="topic-title">${escapeHtml(subject.topic || subject.title)}</div>
            <span class="mode-pill ${isWrongOnlyMode ? 'wrong-mode' : ''}">
              ${isWrongOnlyMode ? `错题重做模式（共 ${total} 题）` : `专项测验（共 ${total} 题）`}
            </span>
          </div>
      `;

      activeQuestions.forEach((q, idx) => {
        const letters = ['A', 'B', 'C', 'D'];
        html += `
          <div class="q-block">
            <div class="q-title"><span class="q-num">第 ${idx + 1} 题</span>${escapeHtml(q.question)}</div>
            <div class="options-list">
              ${q.options.map((opt, oIdx) => {
                const letter = letters[oIdx];
                const checked = userAnswers[idx] === letter;
                return `
                  <label class="opt-item ${checked ? 'selected' : ''}" onclick="selectOption(${idx}, '${letter}')">
                    <input type="radio" name="q_${idx}" ${checked ? 'checked' : ''} />
                    <span>${escapeHtml(opt)}</span>
                  </label>
                `;
              }).join('')}
            </div>
          </div>
        `;
      });

      html += `
          <div class="submit-bar">
            <span style="font-size:0.88rem; color:var(--muted);">已作答：<strong>${answeredCount} / ${total}</strong></span>
            <button class="btn-primary" onclick="submitQuiz()">交卷并查看解析</button>
          </div>
        </div>
      `;
      document.getElementById('mainContent').innerHTML = html;
    }

    function submitQuiz() {
      const total = activeQuestions.length;
      if (Object.keys(userAnswers).length < total) {
        if (!confirm(`还有 ${total - Object.keys(userAnswers).length} 题未作答，确定直接交卷吗？`)) return;
      }
      isSubmitted = true;
      renderResult();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function renderResult() {
      const total = activeQuestions.length;
      let correctCount = 0;
      const wrongItems = [];

      activeQuestions.forEach((q, idx) => {
        const mine = userAnswers[idx] || '未作答';
        const right = (q.answer || '').trim().toUpperCase();
        if (mine === right) {
          correctCount++;
        } else {
          wrongItems.push({ q, mine, right, idx: idx + 1 });
        }
      });

      const accuracy = Math.round((correctCount / total) * 100);
      const score = accuracy;

      let html = `
        <div class="card">
          <div class="result-header">
            <div class="result-icon">${accuracy === 100 ? '🏆' : '✓'}</div>
            <h2>专项测验完成！</h2>
            <p>${accuracy === 100 ? '全部答对，这一节已经稳稳拿下了！' : '错题已自动归集在下方，点击展开解析并立刻重做一遍。'}</p>
          </div>

          <div class="score-grid">
            <div class="score-box">
              <div class="label">本次得分</div>
              <div class="val">${score} 分</div>
            </div>
            <div class="score-box">
              <div class="label">正确率</div>
              <div class="val green">${accuracy}%</div>
            </div>
            <div class="score-box">
              <div class="label">答对 / 总题数</div>
              <div class="val">${correctCount} / ${total}</div>
            </div>
          </div>

          <div class="result-actions">
            ${wrongItems.length > 0 ? `<button class="btn-danger" id="redoWrongBtn">重做错题（${wrongItems.length} 题）</button>` : ''}
            <button class="btn-primary" onclick="startSubject('${currentSubject}', false)">重新开始全部题目</button>
          </div>
        </div>
      `;

      if (wrongItems.length > 0) {
        html += `<div class="card"><div class="accordion-title">📌 错题汇总与解析（点击展开详情）</div>`;
        wrongItems.forEach((item, i) => {
          html += `
            <div class="wrong-card ${i === 0 ? 'open' : ''}" onclick="this.classList.toggle('open')">
              <div class="wrong-summary">
                <span>${item.idx}. ${escapeHtml(item.q.question)}</span>
                <span class="wrong-tag">你的答案: ${item.mine}</span>
              </div>
              <div class="wrong-detail" onclick="event.stopPropagation()">
                <div class="ans-row">
                  <span class="ans-mine">你的选择：${item.mine}</span>
                  <span class="ans-right">正确答案：${item.right}</span>
                </div>
                <div class="exp-box">${escapeHtml(item.q.explanation || '暂无解析')}</div>
              </div>
            </div>
          `;
        });
        html += `</div>`;
      }

      document.getElementById('mainContent').innerHTML = html;

      const redoBtn = document.getElementById('redoWrongBtn');
      if (redoBtn) {
        redoBtn.onclick = () => startSubject(currentSubject, true, wrongItems.map(x => x.q));
      }
    }

    function escapeHtml(str) {
      return String(str || '').replace(/[&<>"']/g, m => ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[m]));
    }

    pullQuizData(false);
  </script>
</body>
</html>
