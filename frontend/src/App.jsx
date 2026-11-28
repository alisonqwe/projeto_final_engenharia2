import React, { useEffect, useMemo, useState } from 'react';
import { api } from './api';
import { Search, BriefcaseBusiness, UserRound, LogOut, Menu, X, MapPin, CalendarDays, ArrowRight, CheckCircle2, Clock3, Wrench, ShieldCheck, Plus, RefreshCw } from 'lucide-react';

const emptyLogin = { email: '', senha: '', tipo_usuario: 'CLIENTE' };
const emptyClient = { nome:'', email:'', senha:'', contato:'', endereco:'', cpf:'' };
const emptyPro = { ...emptyClient, bairro:'', especialidade:'', disponibilidade:'', descricao_profissional:'' };
const today = new Date().toLocaleDateString('en-CA');

function Field({ label, ...props }) {
  return <label className="field"><span>{label}</span><input {...props} /></label>;
}
function Status({ value }) {
  const labels = { PENDENTE:'Pendente', EM_ANDAMENTO:'Em andamento', CONCLUIDO:'Concluído', CANCELADO:'Cancelado', RECUSADO:'Recusado' };
  return <span className={`status ${(value || '').toLowerCase()}`}>{labels[value] || value}</span>;
}
function App() {
  const [token, setToken] = useState(() => localStorage.getItem('cs_token') || '');
  const [role, setRole] = useState(() => localStorage.getItem('cs_role') || 'CLIENTE');
  const [page, setPage] = useState(token ? 'buscar' : 'inicio');
  const [login, setLogin] = useState(emptyLogin);
  const [registerRole, setRegisterRole] = useState('CLIENTE');
  const [client, setClient] = useState(emptyClient);
  const [pro, setPro] = useState(emptyPro);
  const [filters, setFilters] = useState({ especialidade:'', bairro:'' });
  const [pros, setPros] = useState([]);
  const [services, setServices] = useState([]);
  const [selected, setSelected] = useState(null);
  const [request, setRequest] = useState({ nome:'', endereco:'', descricao:'', data_inicial:today });
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState({ type:'', text:'' });
  const [mobileOpen, setMobileOpen] = useState(false);

  const logged = Boolean(token);
  const userLabel = role === 'CLIENTE' ? 'Cliente' : 'Prestador';
  const show = (type, text) => { setNotice({type,text}); window.scrollTo({top:0,behavior:'smooth'}); };
  const run = async fn => {
    setBusy(true); setNotice({type:'',text:''});
    try { await fn(); } catch (e) { show('error', e.message); } finally { setBusy(false); }
  };

  useEffect(() => { if (token) loadServices(); }, [token]);
  useEffect(() => { if (page === 'buscar') loadPros(); }, [page]);

  async function loadPros(e) {
    e?.preventDefault();
    await run(async () => {
      const params = new URLSearchParams();
      if (filters.especialidade.trim()) params.set('especialidade', filters.especialidade.trim());
      if (filters.bairro.trim()) params.set('bairro', filters.bairro.trim());
      params.set('pagina','1'); params.set('limite','50');
      setPros(await api(`/prestadores?${params.toString()}`));
    });
  }
  async function loadServices() {
    if (!token) return;
    await run(async () => setServices(await api('/servicos', {}, token)));
  }
  async function doLogin(e) {
    e.preventDefault();
    await run(async () => {
      const result = await api('/login', { method:'POST', body:JSON.stringify(login) });
      localStorage.setItem('cs_token', result.token_acesso);
      localStorage.setItem('cs_role', login.tipo_usuario);
      setToken(result.token_acesso); setRole(login.tipo_usuario); setPage('buscar');
      show('success','Login realizado com sucesso.');
    });
  }
  async function doRegister(e) {
    e.preventDefault();
    await run(async () => {
      const payload = registerRole === 'CLIENTE' ? client : pro;
      await api(registerRole === 'CLIENTE' ? '/clientes' : '/prestadores', { method:'POST', body:JSON.stringify(payload) });
      setLogin({ email:payload.email, senha:payload.senha, tipo_usuario:registerRole });
      setPage('login'); show('success','Cadastro concluído! Entre com seu e-mail e senha.');
    });
  }
  async function submitRequest(e) {
    e.preventDefault();
    if (!selected) return;
    await run(async () => {
      await api('/servicos', { method:'POST', body:JSON.stringify({ ...request, prestador_id:selected.id }) }, token);
      setSelected(null); setRequest({nome:'',endereco:'',descricao:'',data_inicial:today});
      setPage('meus'); await loadServices(); show('success','Solicitação enviada ao prestador!');
    });
  }
  async function answerService(id, decisao) {
    await run(async () => {
      await api(`/servicos/${id}/resposta`, { method:'PATCH', body:JSON.stringify({decisao}) }, token);
      await loadServices(); show('success', decisao === 'ACEITAR' ? 'Solicitação aceita.' : 'Solicitação recusada.');
    });
  }
  function logout() {
    localStorage.removeItem('cs_token'); localStorage.removeItem('cs_role');
    setToken(''); setRole('CLIENTE'); setPage('inicio'); setServices([]); setSelected(null);
  }
  const navigate = p => { setPage(p); setSelected(null); setMobileOpen(false); setNotice({type:'',text:''}); };

  return <div className="app-shell">
    <header className="topbar"><div className="nav-wrap">
      <button className="brand" onClick={() => navigate(logged ? 'buscar' : 'inicio')}><span className="brand-icon"><Wrench size={20}/></span><span>conecta<span className="brand-light">serviços</span></span></button>
      <button className="mobile-toggle" onClick={() => setMobileOpen(!mobileOpen)} aria-label="Abrir menu">{mobileOpen ? <X/> : <Menu/>}</button>
      <nav className={mobileOpen ? 'nav-links open' : 'nav-links'}>
        {logged ? <>
          <button className={page==='buscar'?'active':''} onClick={() => navigate('buscar')}>{role==='CLIENTE'?'Encontrar profissionais':'Profissionais'}</button>
          <button className={page==='meus'?'active':''} onClick={() => {navigate('meus'); loadServices();}}>Meus serviços</button>
          <span className="user-pill"><UserRound size={15}/>{userLabel}</span>
          <button className="logout" onClick={logout}><LogOut size={16}/> Sair</button>
        </> : <>
          <button onClick={() => navigate('login')}>Entrar</button><button className="nav-cta" onClick={() => navigate('cadastro')}>Criar conta <ArrowRight size={15}/></button>
        </>}
      </nav>
    </div></header>

    <main className="main">
      {notice.text && <div className={`notice ${notice.type}`}><span>{notice.text}</span><button onClick={() => setNotice({type:'',text:''})}><X size={16}/></button></div>}
      {page==='inicio' && <section className="hero">
        <div className="hero-copy"><div className="eyebrow"><span/> SERVIÇOS AUTÔNOMOS, SEM COMPLICAÇÃO</div><h1>O profissional certo para <em>resolver</em> o que você precisa.</h1><p>Conectamos você a profissionais autônomos da sua região. Encontre, solicite e acompanhe serviços em um só lugar.</p>
          <div className="hero-actions"><button className="btn primary" onClick={() => navigate('cadastro')}>Começar agora <ArrowRight size={17}/></button><button className="btn secondary" onClick={() => navigate('login')}>Já tenho uma conta</button></div>
          <div className="trust"><ShieldCheck size={17}/> Cadastro simples · Contato direto · Solicitações organizadas</div>
        </div>
        <div className="hero-art"><div className="art-circle"><div className="art-card main-art"><div className="art-icon"><Wrench size={27}/></div><div><b>Seu próximo serviço</b><small>Encontre quem entende do assunto</small></div><CheckCircle2 className="check" size={22}/></div><div className="art-card mini-art"><div className="avatar">JS</div><div><b>João Silva</b><small>Eletricista · Disponível</small></div><span className="online"/></div><div className="art-sticker"><BriefcaseBusiness size={24}/><b>Conexões que resolvem.</b></div></div></div>
        </div>
        <div className="feature-row"><div><Search/><b>Encontre</b><span>Busque por especialidade e bairro.</span></div><div><CalendarDays/><b>Solicite</b><span>Envie os detalhes e a data desejada.</span></div><div><CheckCircle2/><b>Acompanhe</b><span>Veja o andamento das solicitações.</span></div></div>
      </section>}

      {page==='login' && <section className="auth-layout"><div className="auth-aside"><div className="eyebrow"><span/> BEM-VINDO DE VOLTA</div><h1>Que bom ter você <em>por aqui.</em></h1><p>Acesse sua conta para encontrar profissionais ou gerenciar seus serviços.</p><div className="aside-note"><ShieldCheck/> Seus dados são utilizados apenas para o funcionamento da plataforma.</div></div>
        <form className="panel auth-panel" onSubmit={doLogin}><div className="panel-heading"><span className="panel-icon"><UserRound/></span><h2>Entrar na plataforma</h2><p>Informe seus dados de acesso.</p></div>
          <label className="field"><span>Tipo de conta</span><select value={login.tipo_usuario} onChange={e=>setLogin({...login,tipo_usuario:e.target.value})}><option value="CLIENTE">Cliente</option><option value="PRESTADOR">Prestador</option></select></label>
          <Field label="E-mail" type="email" required value={login.email} onChange={e=>setLogin({...login,email:e.target.value})} placeholder="voce@email.com"/>
          <Field label="Senha" type="password" required value={login.senha} onChange={e=>setLogin({...login,senha:e.target.value})} placeholder="Sua senha"/>
          <button className="btn primary full" disabled={busy}>{busy?'Entrando...':'Entrar'} <ArrowRight size={17}/></button><p className="form-foot">Ainda não tem conta? <button type="button" onClick={()=>navigate('cadastro')}>Cadastre-se</button></p>
        </form></section>}

      {page==='cadastro' && <section className="auth-layout register-layout"><div className="auth-aside"><div className="eyebrow"><span/> FAÇA PARTE DA CONECTA</div><h1>Boas parcerias começam com uma <em>conexão.</em></h1><p>Crie sua conta para contratar serviços ou divulgar seu trabalho como profissional autônomo.</p><div className="aside-note"><ShieldCheck/> Senhas protegidas e dados sensíveis não são exibidos publicamente.</div></div>
        <form className="panel auth-panel register-panel" onSubmit={doRegister}><div className="panel-heading"><span className="panel-icon"><Plus/></span><h2>Criar sua conta</h2><p>Preencha os dados para continuar.</p></div>
          <label className="field"><span>Quero me cadastrar como</span><select value={registerRole} onChange={e=>setRegisterRole(e.target.value)}><option value="CLIENTE">Cliente</option><option value="PRESTADOR">Prestador</option></select></label>
          {(registerRole==='CLIENTE'?client:pro) && <div className="form-grid">
            <Field label="Nome completo" required minLength="3" value={(registerRole==='CLIENTE'?client:pro).nome} onChange={e=>registerRole==='CLIENTE'?setClient({...client,nome:e.target.value}):setPro({...pro,nome:e.target.value})} placeholder="Seu nome"/>
            <Field label="E-mail" type="email" required value={(registerRole==='CLIENTE'?client:pro).email} onChange={e=>registerRole==='CLIENTE'?setClient({...client,email:e.target.value}):setPro({...pro,email:e.target.value})} placeholder="voce@email.com"/>
            <Field label="Senha (mín. 8 caracteres)" type="password" minLength="8" maxLength="72" required value={(registerRole==='CLIENTE'?client:pro).senha} onChange={e=>registerRole==='CLIENTE'?setClient({...client,senha:e.target.value}):setPro({...pro,senha:e.target.value})} placeholder="Crie uma senha"/>
            <Field label="Contato" required minLength="10" maxLength="20" value={(registerRole==='CLIENTE'?client:pro).contato} onChange={e=>registerRole==='CLIENTE'?setClient({...client,contato:e.target.value}):setPro({...pro,contato:e.target.value})} placeholder="(00) 00000-0000"/>
            <Field label="CPF (11 números)" required pattern="[0-9]{11}" maxLength="11" value={(registerRole==='CLIENTE'?client:pro).cpf} onChange={e=>registerRole==='CLIENTE'?setClient({...client,cpf:e.target.value.replace(/\\D/g,'')}):setPro({...pro,cpf:e.target.value.replace(/\\D/g,'')})} placeholder="Somente números"/>
            <Field label="Endereço" value={(registerRole==='CLIENTE'?client:pro).endereco} onChange={e=>registerRole==='CLIENTE'?setClient({...client,endereco:e.target.value}):setPro({...pro,endereco:e.target.value})} placeholder="Rua, número, complemento"/>
            {registerRole==='PRESTADOR' && <>
              <Field label="Bairro" value={pro.bairro} onChange={e=>setPro({...pro,bairro:e.target.value})} placeholder="Seu bairro"/>
              <Field label="Especialidade" required minLength="3" value={pro.especialidade} onChange={e=>setPro({...pro,especialidade:e.target.value})} placeholder="Ex.: Eletricista"/>
              <Field label="Disponibilidade" value={pro.disponibilidade} onChange={e=>setPro({...pro,disponibilidade:e.target.value})} placeholder="Ex.: Seg. a sex., horário comercial"/>
              <label className="field span-two"><span>Descrição profissional</span><textarea rows="3" value={pro.descricao_profissional} onChange={e=>setPro({...pro,descricao_profissional:e.target.value})} placeholder="Conte um pouco sobre sua experiência..."/></label>
            </>}
          </div>}
          <button className="btn primary full" disabled={busy}>{busy?'Cadastrando...':'Finalizar cadastro'} <ArrowRight size={17}/></button><p className="form-foot">Já possui conta? <button type="button" onClick={()=>navigate('login')}>Entrar</button></p>
        </form></section>}

      {page==='buscar' && <section className="content-page"><div className="page-intro"><div><div className="eyebrow"><span/> PROFISSIONAIS DA SUA REGIÃO</div><h1>Encontre quem pode <em>ajudar.</em></h1><p>Use os filtros para encontrar o profissional ideal para seu serviço.</p></div><div className="intro-icon"><Search size={29}/></div></div>
        <form className="filter-bar" onSubmit={loadPros}><label className="field"><span>Especialidade</span><input value={filters.especialidade} onChange={e=>setFilters({...filters,especialidade:e.target.value})} placeholder="Ex.: Eletricista"/></label><label className="field"><span>Bairro</span><input value={filters.bairro} onChange={e=>setFilters({...filters,bairro:e.target.value})} placeholder="Ex.: Centro"/></label><button className="btn primary search-btn" disabled={busy}><Search size={17}/> Buscar</button></form>
        <div className="section-title"><div><h2>Profissionais disponíveis</h2><p>{pros.length} resultado(s) encontrado(s)</p></div><button className="icon-button" onClick={()=>loadPros()} title="Atualizar"><RefreshCw size={17}/></button></div>
        {pros.length===0 ? <div className="empty"><div className="empty-icon"><BriefcaseBusiness/></div><h3>Nenhum profissional encontrado</h3><p>Tente alterar os filtros ou limpar a busca para ver mais resultados.</p><button className="btn secondary" onClick={()=>{setFilters({especialidade:'',bairro:''});setTimeout(()=>loadPros(),0);}}>Limpar filtros</button></div> :
          <div className="pro-grid">{pros.map(p=><article className="pro-card" key={p.id}><div className="pro-top"><div className="pro-avatar">{(p.nome||'P').split(' ').slice(0,2).map(x=>x[0]).join('').toUpperCase()}</div><span className="verified"><CheckCircle2 size={14}/> Cadastrado</span></div><h3>{p.nome}</h3><div className="specialty">{p.especialidade}</div><p className="pro-description">{p.descricao_profissional || 'Profissional cadastrado na plataforma.'}</p><div className="pro-meta">{p.bairro&&<span><MapPin size={14}/>{p.bairro}</span>}{p.disponibilidade&&<span><Clock3 size={14}/>{p.disponibilidade}</span>}</div>{role==='CLIENTE'&&<button className="btn primary full" onClick={()=>{setSelected(p);setRequest({...request,nome:p.especialidade});}}>Solicitar serviço <ArrowRight size={16}/></button>}</article>)}</div>}
      </section>}

      {selected && <div className="modal-backdrop" onMouseDown={e=>{if(e.target===e.currentTarget)setSelected(null);}}><form className="panel request-modal" onSubmit={submitRequest}><button type="button" className="modal-close" onClick={()=>setSelected(null)}><X/></button><div className="panel-heading"><span className="panel-icon"><CalendarDays/></span><h2>Solicitar serviço</h2><p>Pedido para <b>{selected.nome}</b> · {selected.especialidade}</p></div><Field label="Nome do serviço" required minLength="3" value={request.nome} onChange={e=>setRequest({...request,nome:e.target.value})} placeholder="Ex.: Instalação elétrica"/><Field label="Endereço onde será realizado" required minLength="5" value={request.endereco} onChange={e=>setRequest({...request,endereco:e.target.value})} placeholder="Rua, número, bairro"/><label className="field"><span>Descrição do que precisa</span><textarea required minLength="10" rows="4" value={request.descricao} onChange={e=>setRequest({...request,descricao:e.target.value})} placeholder="Descreva o serviço com detalhes..."/></label><Field label="Data desejada" type="date" required min={today} value={request.data_inicial} onChange={e=>setRequest({...request,data_inicial:e.target.value})}/><button className="btn primary full" disabled={busy}>{busy?'Enviando...':'Enviar solicitação'} <ArrowRight size={17}/></button></form></div>}

      {page==='meus' && <section className="content-page"><div className="page-intro"><div><div className="eyebrow"><span/> ACOMPANHAMENTO</div><h1>Meus <em>serviços.</em></h1><p>{role==='CLIENTE'?'Acompanhe as solicitações que você enviou.':'Gerencie as solicitações recebidas.'}</p></div><div className="intro-icon"><BriefcaseBusiness size={29}/></div></div>
        <div className="section-title"><div><h2>{role==='CLIENTE'?'Solicitações realizadas':'Solicitações recebidas'}</h2><p>{services.length} serviço(s)</p></div><button className="icon-button" onClick={loadServices} title="Atualizar"><RefreshCw size={17}/></button></div>
        {services.length===0 ? <div className="empty"><div className="empty-icon"><CalendarDays/></div><h3>Você ainda não tem serviços</h3><p>{role==='CLIENTE'?'Encontre um profissional e envie sua primeira solicitação.':'Quando clientes solicitarem seus serviços, eles aparecerão aqui.'}</p>{role==='CLIENTE'&&<button className="btn primary" onClick={()=>navigate('buscar')}>Encontrar profissionais <ArrowRight size={16}/></button>}</div> :
        <div className="service-list">{services.map(s=><article className="service-card" key={s.id}><div className="service-heading"><div><span className="service-id">SOLICITAÇÃO #{s.id}</span><h3>{s.nome}</h3></div><Status value={s.status}/></div><p>{s.descricao}</p><div className="service-details"><span><MapPin size={15}/>{s.endereco}</span><span><CalendarDays size={15}/>{new Date(`${s.data_inicial}T00:00:00`).toLocaleDateString('pt-BR')}</span><span>Prestador #{s.prestador_id}</span></div>{role==='PRESTADOR'&&s.status==='PENDENTE'&&<div className="service-actions"><button className="btn primary" disabled={busy} onClick={()=>answerService(s.id,'ACEITAR')}><CheckCircle2 size={16}/> Aceitar</button><button className="btn danger" disabled={busy} onClick={()=>answerService(s.id,'RECUSAR')}>Recusar</button></div>}</article>)}</div>}
      </section>}
    </main>
    <footer className="footer"><div><b>conecta<span>serviços</span></b><p>Conectando pessoas e profissionais.</p></div><span>Projeto acadêmico · Engenharia de Software II</span></footer>
  </div>;
}
export default App;
