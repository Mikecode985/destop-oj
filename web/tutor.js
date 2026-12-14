// The model supplies bounded data only. Labels are text, and all shapes are drawn locally.
const tutor = (() => {
  const byId = id => document.getElementById(id);
  const figureSpec = 'figure 为 JSON 对象。数组、队列或网格用 {"rows":[["2","4","7"]],"focus":[1],"labels":["","mid",""],"caption":"说明"}，最多 10 行 12 列，focus 和 labels 按行展开从 0 计数。图或树用 {"nodes":["A","B","C"],"edges":[[0,1],[0,2]],"directed":true,"focus":[0],"caption":"说明"}，边端点用从 0 开始的整数，最多 9 个节点。每个值尽量短。不要 HTML、SVG 或脚本。';
  const lessonSpec = '只返回 JSON 对象 {"title":"主题","steps":[{"title":"观察","figure":{},"question":"明确的问题","choices":["选项一","选项二","选项三"],"answer":"B","hint":"不透露答案的提示","why":"答对后简短解释原因"}]}。给出 3–5 步，每步只有一个问题。由读题和样例手算过渡到不变量、边界和关键 C++ 表达式。单选题给 2–4 个选项，不加字母前缀，answer 用正确选项的大写字母。至少一道短填空题，省略 choices，answer 用唯一的数值或明确限定的 C++ 片段，等价写法放在 aliases 数组。逐题验算，题干交代所有已知条件，不给整题答案或完整程序。每步配相关图。' + figureSpec;
  const boardSpec = '图解用 {"title":"标题","frames":[图1,图2]}，给 1–8 帧，每帧都是一个 figure 对象，caption 说明这一步的变化。' + figureSpec;
  const pages = [];
  let current, activeLesson, home, previousMode;
  const narrow = () => matchMedia('(max-width: 850px)').matches;
  const node = (tag, cls, text) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text != null) el.textContent = text;
    return el;
  };
  function button(text, click, cls = '') {
    const el = node('button', cls, text);
    el.type = 'button';
    el.onclick = click;
    return el;
  }
  const textOf = (s, max = 360) => ['string','number'].includes(typeof s) ? String(s).trim().slice(0,max) : '';
  function readFigure(o) {
    if (!o || typeof o !== 'object') return null;
    const f = { caption: textOf(o.caption), focus: Array.isArray(o.focus) ? o.focus.filter(Number.isInteger).slice(0,120) : [] };
    if (Array.isArray(o.nodes) && o.nodes.length && o.nodes.length <= 9 && Array.isArray(o.edges)) {
      f.nodes = o.nodes.map(v => textOf(v, 12));
      f.directed = o.directed === true;
      f.edges = o.edges.slice(0,36).filter(e => Array.isArray(e) && e.length >= 2 && e[0] !== e[1] &&
        e.slice(0,2).every(i => Number.isInteger(i) && i >= 0 && i < f.nodes.length)).map(e => e.slice(0,2));
      return f;
    }
    if (!Array.isArray(o.rows) || !o.rows.length || o.rows.length > 10 ||
        !o.rows.every(r => Array.isArray(r) && r.length && r.length <= 12)) return null;
    f.rows = o.rows.map(r => r.map(v => textOf(v, 30)));
    f.labels = Array.isArray(o.labels) ? o.labels.slice(0,120).map(v => textOf(v, 18)) : [];
    return f;
  }
  function graph(f) {
    const svg = (tag, attrs) => {
      const el = document.createElementNS('http://www.w3.org/2000/svg',tag);
      for (const [k,v] of Object.entries(attrs)) el.setAttribute(k, v);
      return el;
    };
    const scene = svg('svg', { viewBox:'0 0 440 320', role:'img', 'aria-label':f.edges.map(([a,b]) => f.nodes[a]+(f.directed?' 到 ':' 与 ')+f.nodes[b]).join('，') || f.nodes.join('，') });
    const pos = f.nodes.map((_,i) => {
      const angle = 2*Math.PI*i/f.nodes.length - Math.PI/2;
      return [220 + 170*Math.cos(angle),160 + 120*Math.sin(angle)];
    });
    f.edges.forEach(([a,b]) => {
      const [x,y]=pos[a], [u,v]=pos[b], angle=Math.atan2(v-y,u-x);
      const line=svg('g',{transform:'translate('+x+' '+y+') rotate('+angle*180/Math.PI+')'});
      const end=Math.hypot(v-y,u-x)-26;
      line.append(svg('line',{x1:26,x2:end,stroke:'#637e7a','stroke-width':2.5}));
      if(f.directed) line.append(svg('path',{d:'M '+end+' 0 l -11 -6 v 12 Z',fill:'#385954'}));
      scene.append(line);
    });
    f.nodes.forEach((name,i) => {
      const [x,y]=pos[i], on=f.focus.includes(i);
      scene.append(svg('circle',{cx:x,cy:y,r:25,fill:on?'#126550':'#ffffff',stroke:'#126550','stroke-width':2}));
      const label=svg('text',{x,y:y+5,'text-anchor':'middle',fill:on?'white':'#123c35','font-size':15,'font-weight':700});
      if(name.length>3) { label.setAttribute('textLength',42); label.setAttribute('lengthAdjust','spacingAndGlyphs'); }
      label.textContent=name;
      scene.append(label);
    });
    return scene;
  }
  function figure(f) {
    const wrap=node('figure','tb-figure'), stage=node('div','tb-stage');
    if(f.nodes) stage.append(graph(f));
    else {
      const cells=node('div','tb-grid');
      cells.style.setProperty('--cols',Math.max(...f.rows.map(r=>r.length)));
      let i=0;
      f.rows.forEach((row,r)=>row.forEach((v,c)=>{
        const col=node('div','tb-slot');
        col.style.gridRow=String(r+1);
        const cell=node('span','tb-cell'+(f.focus.includes(i)?' marked':''),v);
        if (f.focus.includes(i)) cell.setAttribute('aria-label',v+'，当前关注');
        col.append(cell);
        if(f.labels[i]) col.append(node('small','',f.labels[i]));
        cells.append(col);
        i++;
      }));
      stage.append(cells);
    }
    wrap.append(stage);
    if(f.caption) wrap.append(node('figcaption','',f.caption));
    return wrap;
  }
  function heading(kicker,title) {
    const el=node('header','tb-heading');
    el.append(node('span','tb-eyebrow',kicker),node('h2','',title));
    return el;
  }
  function animation(frames) {
    let i=0;
    const view=node('div','tb-view'), frame=node('div'), bar=node('div','tb-actions');
    const prev=button('上一步',()=>{i--; redraw();}), next=button('下一步',()=>{i++; redraw();},'tb-primary');
    const count=node('span','tb-count');
    function redraw(){
      frame.replaceChildren(figure(frames[i]));
      count.textContent=(i+1)+' / '+frames.length;
      prev.disabled=i===0;
      next.disabled=i===frames.length-1;
    }
    frame.setAttribute('aria-live','polite');
    bar.append(prev,count,next);
    view.append(frame);
    if(frames.length>1) view.append(bar);
    redraw();
    return view;
  }
  function switchPane(on){
    byId('tutorLayout').classList.toggle('show-board',on);
    byId('tutorSwitch').textContent=on?'回到对话':'显示白板';
  }
  function zoom(on){
    byId('tutorLayout').classList.toggle('wide',on);
    byId('tutorZoom').textContent=on?'还原':'放大';
    byId('tutorZoom').setAttribute('aria-pressed',String(on));
  }
  function show(page,focus=true) {
    current=page;
    if(page.stepContext) {
      activeLesson=page;
      if(aiMode==='guide') guideControls();
    }
    const surface=byId('tutorSurface');
    surface.replaceChildren(page.content);
    surface.scrollTop=0;
    const select=byId('tutorPages');
    select.replaceChildren(...pages.map((p,i)=>new Option((i+1)+' · '+p.title,i)));
    select.value=String(pages.indexOf(page));
    if(focus && narrow()) switchPane(true);
  }
  function create(title,content,focus=true){
    const page={title,content};
    pages.push(page);
    show(page,focus);
    return page;
  }
  function link(parent,page,label){
    parent.append(button(label || '在白板查看',()=>show(page),'tb-link'));
  }
  function questionCard(s) {
    const choices=Array.isArray(s?.choices)?s.choices.map(v=>textOf(v,180)):[];
    const answer=textOf(s?.answer,140);
    if(!textOf(s?.question)||!answer||!textOf(s?.why)||!textOf(s?.hint)) return null;
    if(choices.length && (choices.length<2 || choices.length>4 || choices.some(v=>!v) ||
      !/^[A-D]$/.test(answer) || answer.charCodeAt(0)-65>=choices.length)) return null;
    return {title:textOf(s.title,50),figure:readFigure(s.figure),question:textOf(s.question,600),
      choices,answer,aliases:Array.isArray(s.aliases)?s.aliases.slice(0,6).map(v=>textOf(v,140)).filter(Boolean):[],
      hint:textOf(s.hint),why:textOf(s.why,600)};
  }
  function parseLesson(o){
    const steps=Array.isArray(o?.steps)?o.steps.slice(0,6).map(questionCard):[];
    if(steps.length<2 || steps.some(s=>!s)) throw Error('引导题格式不完整，请重试。');
    return {title:textOf(o.title,60)||'分步练习',steps};
  }
  const demos=[
    {title:'BFS · 巡查岛屿',steps:[
      {title:'判断相邻格',figure:{rows:[[1,1,0],[1,0,1],[0,1,1]],focus:[0],caption:'从左上角出发。1 是陆地，0 是水，只能上下左右行走。'},question:'从高亮的起点走一步，可以到达几格陆地？',choices:['1 格','2 格','3 格'],answer:'B',hint:'先排除地图外的方向，再检查右边和下边。',why:'起点的右边和下边都是陆地。斜角不相连。'},
      {title:'维护队列',figure:{rows:[['(1,2)','(2,1)']],labels:['队首','队尾'],focus:[0],caption:'起点已经出队。先向右、再向下入队，坐标从 1 开始。'},question:'取出队首格后，用哪个操作把它移出 C++ 的 queue？',choices:['q.front()','q.pop_back()','q.pop()'],answer:'C',hint:'读取、移除是两个操作，队列遵循先进先出。',why:'front() 仅读取，pop() 才移除。新格在入队时就要标记，避免被重复发现。'},
      {title:'累计周长',figure:{rows:[[1,1,0],[1,0,1],[0,1,1]],focus:[0,1,3],caption:'只看左上角高亮的三个陆地格，遇到水或地图外都计一条边。'},question:'这座岛的总周长是多少？填一个整数。',answer:'8',hint:'从三个格子的 12 条边开始。每条公共边被重复计入了几次？',why:'两个相邻格之间的公共边各抵消两次。12 − 2 × 2 = 8。'}]},
    {title:'二分 · 找左边界',steps:[
      {title:'定位中点',figure:{rows:[[1,3,3,5,8]],labels:['0','1','2','3','4'],focus:[0,4],caption:'在闭区间 [0, 4] 中找第一个 ≥ 3 的位置，下标从 0 开始。'},question:'mid = l + (r - l) / 2，第一次 mid 是多少？',answer:'2',hint:'除法向下取整，求的是下标。',why:'0 + (4 − 0) / 2 = 2。'},
      {title:'保留候选',figure:{rows:[[1,3,3,5,8]],labels:['l','','mid','','r'],focus:[2],caption:'当 l < r 时继续二分，mid 处的值正好等于 3。'},question:'还要找最左侧的位置，下一步应该怎么缩小闭区间？',choices:['r = mid','l = mid + 1','立即返回 mid'],answer:'A',hint:'左边可能还有相同的值，同时不能丢掉当前候选。',why:'第一个符合条件的位置不会在 mid 右边，因此保留 [l, mid]。'},
      {title:'判断边界',figure:{rows:[[1,3,3,5,8]],labels:['0','1','2','3','4'],focus:[0,1,2],caption:'此时范围为 [0, 2]，继续使用相同的规则。'},question:'最终第一个不小于 3 的下标是多少？',answer:'1',hint:'检查下标 0 和 1 分别是否满足条件。',why:'下标 0 对应 1，不满足。下标 1 首次满足条件。'}]},
  ];
  function startLesson(lesson,local=false){
    const {title,steps}=lesson;
    const content=node('article','tb-paper'), panel=node('div','tb-task');
    content.append(heading(local?'本地示例 · 引导练习':'AI 引导练习',title),panel);
    const page=create(title,content);
    const progress=steps.map(()=>({attempts:0,value:'',hint:false,solved:false,revealed:false}));
    let index=0;
    page.stepContext=()=>{
      const s=steps[index], p=progress[index];
      return JSON.stringify({title,step:index+1,question:s.question,choices:s.choices,figure:s.figure,student:p.value,solved:p.solved});
    };
    activeLesson=page;
    guideControls();
    function render(){
      const s=steps[index], p=progress[index];
      const nav=node('nav','tb-steps');
      nav.setAttribute('aria-label','引导步骤');
      steps.forEach((item,i)=>{
        const tab=button((progress[i].solved?'✓ ':'')+(i+1)+' '+item.title,()=>{index=i; render();});
        tab.disabled=i>0&&!progress[i-1].solved;
        if(i===index) tab.setAttribute('aria-current','step');
        nav.append(tab);
      });
      panel.replaceChildren(nav);
      if(s.figure) panel.append(figure(s.figure));
      const form=node('form','tb-form'), prompt=node('h3','',s.question);
      form.append(prompt);
      const choiceList=node('div','tb-options');
      let input;
      if(s.choices.length){
        s.choices.forEach((label,i)=>{
          const letter=String.fromCharCode(65+i);
          const opt=button('',()=>{
            p.value=letter;
            for(const b of choiceList.children) b.setAttribute('aria-pressed',String(b===opt));
            feedback.hidden=true;
          });
          opt.append(node('b','',letter),node('span','',label));
          opt.setAttribute('aria-pressed',String(p.value===letter));
          opt.disabled=p.solved;
          choiceList.append(opt);
        });
        form.append(choiceList);
      }else{
        input=node('input','tb-fill');
        input.setAttribute('aria-label',s.question);
        input.placeholder='填写数值或关键代码';
        input.autocomplete='off';
        input.spellcheck=false;
        input.maxLength=200;
        input.value=p.value;
        input.disabled=p.solved;
        input.oninput=()=>{p.value=input.value;feedback.hidden=true;};
        form.append(input);
      }
      const feedback=node('div','tb-feedback'), actions=node('div','tb-actions');
      feedback.setAttribute('role','status');
      feedback.hidden=true;
      function message(text,kind){
        feedback.hidden=false;
        feedback.className='tb-feedback '+kind;
        feedback.textContent=text;
      }
      const hint=button('给个提示',()=>{ p.hint=true; message(s.hint,'hint'); });
      const normalize=v=>v.normalize('NFKC').trim().replace(/;$/,'').replace(/\s+/g,'');
      form.onsubmit=e=>{
        e.preventDefault();
        if(p.solved) return;
        if(!p.value.trim()){ message('先写下你的答案。','hint'); return; }
        p.attempts++;
        if(![s.answer,...s.aliases].some(v=>normalize(v)===normalize(p.value))){
          p.hint=true;
          message((s.choices.length?'再想一下。':'和预设答案不一致，请检查写法。')+s.hint,'hint');
          input?.focus();
          if(p.attempts>=2 && !s.choices.length && !actions.querySelector('.tb-ask')){
            actions.append(button('检查写法',()=>ask('我填了 '+p.value+'，这个写法是否等价？请解释，不要给出标准答案。'),'tb-ask'),
              button('查看解析',()=>{p.revealed=true;p.solved=true;render();}));
          }
          return;
        }
        p.solved=true;
        aiTranscript.push({role:'assistant',text:title+' · '+s.question+(s.choices.length?'\n'+s.choices.join(' / '):'')},
          {role:'user',text:p.value},{role:'assistant',text:s.why});
        render();
        panel.querySelector('.tb-feedback')?.scrollIntoView({block:'nearest'});
      };
      if(!p.solved){
        const submit=node('button','tb-primary','检查答案');
        submit.type='submit';
        actions.append(hint,submit);
        if(p.hint) message(s.hint,'hint');
      }else{
        message((p.revealed?'参考填法为 '+s.answer+'。':'答对了。')+s.why,p.revealed?'hint':'correct');
        if(index<steps.length-1) actions.append(button('下一步 →',()=>{index++;render();},'tb-primary'));
        else {
          const retry=progress.filter(x=>x.attempts>1).length;
          const revealed=progress.filter(x=>x.revealed).length;
          form.append(node('p','tb-done','已完成 '+steps.length+' 步 · '+(revealed?'有 '+revealed+' 步看过解析，建议再练一次。':retry?'重试过 '+retry+' 步，可点上方步骤回看。':'全部一次答对。')));
          actions.append(button('重新练习',()=>startLesson(lesson,local)),button('出一道变式',()=>generate(title),'tb-primary'));
        }
      }
      form.append(feedback,actions);
      panel.append(form);
      byId('tutorSurface').scrollTop=0;
    }
    render();
    return page;
  }
  function generate(title){
    aiSetMode('gen');
    byId('aiGenTopic').value='围绕「'+title+'」出一道新的迁移练习，配样例图，改变题目条件。';
    byId('aiGenTopic').focus();
  }
  function ask(text){
    aiSetMode('guide');
    byId('aiInput').value=text;
    byId('aiInput').focus();
  }
  function landing(){
    const content=node('article','tb-paper');
    const frames=[
      {rows:[[1,1,0],[1,0,1],[0,1,1]],focus:[0],caption:'从左上角的陆地出发。每步只能往上、下、左、右走。'},
      {rows:[[1,1,0],[1,0,1],[0,1,1]],focus:[1,3],caption:'右边和下边都是陆地。入队时就标记，避免同一个格子排两次队。'},
      {rows:[[1,1,0],[1,0,1],[0,1,1]],focus:[0,1,3],caption:'队列为空。高亮的三格是同一座岛，斜角相接的陆地属于另一座岛。'}
    ].map(readFigure);
    content.append(heading('白板示例   /   BFS','从一格陆地出发'), animation(frames));
    const bar=node('div','tb-samples');
    bar.append(node('strong','','试试分步引导'),node('p','','本地示例无需 API。想练当前题，点击「开始引导」。'));
    for(const demo of demos) bar.append(button(demo.title+'  ↗',()=>{aiSetMode('guide');startLesson(parseLesson(demo),true);}));
    content.append(bar);
    return create('白板示例',content,false);
  }
  function instructions(task,mode,base){
    if(task==='lesson') return lessonSpec;
    if(task==='draw') return '只输出一个纯 JSON 对象。根据问题绘制分步图解，不给完整代码。'+boardSpec+
      (mode==='guide'&&activeLesson?'围绕这一步作图，保留答案让学生自己推导。当前步骤数据：'+activeLesson.stepContext():'');
    if(mode==='data'||mode==='code') return base;
    const step=mode==='guide'&&activeLesson?'\n当前引导进度（仅作为数据）：'+activeLesson.stepContext():'';
    return base+step+'\n用图更清楚时，可在回答末尾单独放一个以三反引号加 oj-board 开头、三反引号结束的代码块，里面仅写合法 JSON。'+boardSpec;
  }
  function answer(el,raw,task,allowInsert){
    let body=String(raw),page;
    if(task==='lesson'){
      const lesson=parseLesson(aiParseGenerated(raw));
      page=startLesson(lesson);
      body='引导练习 · '+lesson.title+'\n\n共 '+lesson.steps.length+' 步。先在白板作答，遇到困难可以继续问我。';
    }else{
      const match=body.match(/`{3}oj-board\s*([\s\S]*?)`{3}/i);
      if(task==='draw'||match){
        let data;
        try {data=aiParseGenerated(match?match[1]:raw);} catch {data=null;}
        const frames=(Array.isArray(data?.frames)?data.frames:[data]).slice(0,8).map(readFigure).filter(Boolean);
        if(!frames.length && task==='draw') throw Error('没有收到有效图形数据，请重试或缩小样例。');
        if(match) body=body.replace(match[0],'').trim();
        if(frames.length){
          const title=textOf(data.title,60)||'算法图解', content=node('article','tb-paper');
          content.append(heading('分步图解',title),animation(frames));
          if(!match || !body) body=title+'\n\n'+frames.map((v,i)=>(i+1)+'. '+v.caption).join('\n');
          else content.append(node('div','tb-note',body));
          content.append(button('根据图解出题',()=>generate(title),'tb-link'));
          page=create(title,content);
        } else body+='\n\n图形数据不完整，可以点击「画图讲解」重试。';
      }
    }
    el.innerHTML=mdToHtml(body);
    aiEnhanceAnswer(el,body,allowInsert);
    if(!page){
      const paper=node('article','tb-paper');
      const article=node('div','ai-msg assistant');
      article.innerHTML=mdToHtml(body);
      aiEnhanceAnswer(article,body,allowInsert);
      paper.append(heading('助教答疑',state.current?.title||'阅读答疑'),article);
      if(activeLesson && aiMode==='guide'){
        const last=current;
        page=create('答疑 · '+body.slice(0,16),paper,false);
        show(last,false);
      }else page=create('答疑 · '+body.slice(0,16),paper,false);
    }
    link(el,page,'白板查看 ↗');
    return body;
  }
  function generated(box,gen){
    if(gen.figure) box.querySelector('.gen-preview-statement').after(figure(gen.figure));
    const samples=node('div','tb-public');
    samples.append(node('strong','','公开样例'));
    for(const pair of gen.samples){
      const row=node('div','tb-pair');
      for(const [k,label] of [['in','输入'],['out','输出']]){
        const part=node('div');
        part.append(node('small','',label),node('pre','',pair[k]));
        row.append(part);
      }
      samples.append(row);
    }
    box.querySelector('.gen-preview-details').before(samples);
    box.querySelector('.gen-preview-details summary').textContent='查看测试数据与参考代码';
    const page=create('新题 · '+gen.title,box);
    const message=aiAddMessage('assistant','新题已生成，保存前请核对题面和样例。');
    link(message,page,'查看「'+gen.title+'」');
    aiTranscript.push({role:'assistant',text:gen.title+'\n\n'+gen.statement_md});
    aiScrollBottom();
  }
  function reset(){
    pages.length=0;
    activeLesson=null;
    zoom(false);
    switchPane(false);
    home=landing();
    guideControls();
  }
  function guideControls(){
    if(aiMode!=='guide') return;
    byId('aiQuick').classList.toggle('hide',!activeLesson);
    byId('aiInput').placeholder=activeLesson?'写下思路或追问这一步，在白板提交答案':'输入主题开始分步引导，或点上方按钮练当前题';
    byId('tutorStart').textContent=activeLesson?'新建引导':'开始引导';
    byId('aiSend').textContent=activeLesson?'发送':'引导';
  }
  function mode(next){
    zoom(false);
    switchPane(false);
    if(next==='guide' && activeLesson && previousMode!=='guide') show(activeLesson,false);
    if(next==='guide'&&!activeLesson) show(home,false);
    previousMode=next;
    byId('tutorStart').textContent='开始引导';
    byId('aiSend').textContent='发送';
    guideControls();
    byId('tutorDraw').hidden=['code','data'].includes(next);
  }
  function bind(){
    byId('tutorPages').onchange=e=>show(pages[Number(e.target.value)]);
    byId('tutorZoom').onclick=()=>zoom(!byId('tutorLayout').classList.contains('wide'));
    byId('tutorSwitch').onclick=()=>switchPane(!byId('tutorLayout').classList.contains('show-board'));
    for(const [id,task,verb] of [['tutorDraw','draw','画图讲解'],['tutorStart','lesson','分步引导']]){
      byId(id).onclick=()=>{
        if(aiBusy){toast('请等待当前回复完成');return;}
        const field=byId('aiInput'), topic=field.value.trim();
        if(!topic&&!state.current&&!aiBookQuote){field.focus();toast('先输入一个主题，或选择题目');return;}
        if(task==='lesson') aiSetMode('guide');
        const text=verb+' · '+(topic||(aiBookQuote?'当前选段':state.current.title));
        if(aiConfig.key && aiConfig.base && aiConfig.model) field.value='';
        aiSend(text,0,task);
      };
    }
    reset();
  }
  function submit(){
    if(aiMode==='guide' && !activeLesson) byId('tutorStart').click();
    else aiSend(byId('aiInput').value);
  }
  return {bind,reset,mode,instructions,answer,readFigure,figure,figureSpec,generated,switchPane,zoom,submit};
})();
