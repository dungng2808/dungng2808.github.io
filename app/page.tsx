"use client";

import { useEffect, useRef, useState } from "react";

type Project = {
  id: string;
  title: string;
  label: string;
  semester: string;
  category: "Java Web" | "C# Application" | "AI & Research";
  summary: string;
  focus: string;
  stack: string[];
  highlights: string[];
  status: "Hoàn thiện" | "Đang phát triển" | "Case study";
  accent: "blue" | "amber" | "violet" | "teal" | "rose";
};

const projects: Project[] = [
  {
    id: "dermora",
    title: "DERMORA",
    label: "AI skincare platform",
    semester: "Kì 8",
    category: "C# Application",
    summary: "Nền tảng chăm sóc da cá nhân hóa, kết nối đánh giá da, routine, sản phẩm, affiliate và vận hành quản trị.",
    focus: "Team product - backend services, AI integration và product features",
    stack: [".NET 8", "Razor Pages", "EF Core", "SQL Server", "AI", "Hangfire"],
    highlights: [
      "Assessment, routine hub, product matching và tracking before/after.",
      "AI service resolver, OpenCV photo validation, Cloudinary và browser push.",
      "Subscription/payment webhook, affiliate dashboard, audit log và admin tools.",
    ],
    status: "Đang phát triển",
    accent: "teal",
  },
  {
    id: "chain-stores",
    title: "ChainStoresSalesManagement",
    label: "Multi-store operations",
    semester: "Kì 5",
    category: "Java Web",
    summary: "Hệ thống nghiệp vụ cho chuỗi cửa hàng, từ POS và tồn kho đến chuyển kho, đơn mua, hoàn trả và báo cáo.",
    focus: "Team project - Java web layers và business-domain implementation",
    stack: ["Java", "Servlet/JSP", "JDBC", "SQL Server", "Tomcat", "VNPay"],
    highlights: [
      "Không gian nghiệp vụ cho Super Admin, Shop Owner, Cashier và Customer.",
      "Sản phẩm, biến thể, serial, tồn kho, purchase/restock/return workflows.",
      "POS order, invoice PDF, payment, coupon, dashboard và audit log.",
    ],
    status: "Hoàn thiện",
    accent: "blue",
  },
  {
    id: "life-skills",
    title: "Life Skills Management",
    label: "Desktop learning system",
    semester: "Kì 5",
    category: "C# Application",
    summary: "Ứng dụng desktop quản lý khóa học kỹ năng sống, lịch học, đăng ký, đánh giá, chứng chỉ và nghiệp vụ quản trị.",
    focus: "Team project - WPF application, business logic và data access layers",
    stack: ["C#", ".NET 8", "WPF", "EF Core", "SQL Server", "Material Design"],
    highlights: [
      "BLL, DAL, repository và GUI được tách theo trách nhiệm.",
      "Course, enrollment, schedule, assessment, certificate, feedback và payment.",
      "Admin reports, backup/restore, notification và quản lý học viên/giảng viên.",
    ],
    status: "Hoàn thiện",
    accent: "violet",
  },
  {
    id: "shoe-store",
    title: "Shoe E-commerce Platform",
    label: "Java web storefront",
    semester: "Kì 4",
    category: "Java Web",
    summary: "Website thương mại điện tử bán giày với trải nghiệm mua hàng, quản lý biến thể sản phẩm và khu vực quản trị.",
    focus: "Java web development - e-commerce flow và administrative operations",
    stack: ["Java 17", "Servlet/JSP", "JDBC", "SQL Server", "Tomcat", "VietQR"],
    highlights: [
      "Catalog sản phẩm, size/màu, hình ảnh, giỏ hàng và đặt đơn.",
      "Đăng nhập, filter tài khoản và đồng bộ quantity trong cart.",
      "Admin quản lý sản phẩm, chi tiết biến thể, đơn hàng và tài khoản.",
    ],
    status: "Hoàn thiện",
    accent: "amber",
  },
  {
    id: "arrow",
    title: "ARROW",
    label: "LLM test-generation research",
    semester: "Kì 9",
    category: "AI & Research",
    summary: "Nghiên cứu workflow repository-aware để sinh, xác minh, sửa lỗi và đánh giá Java unit test bằng LLM.",
    focus: "Research project - pipeline design, adaptive repair và quality evaluation",
    stack: ["Python", "Java", "Maven/Gradle", "LiteLLM", "JaCoCo", "PIT"],
    highlights: [
      "Phân tích build tool, Java version, module context và test style để tạo prompt.",
      "Adaptive repair phân loại lỗi, theo dõi error signature, checkpoint và rollback.",
      "Đo compilation, module pass, coverage, mutation score và test smells.",
    ],
    status: "Case study",
    accent: "rose",
  },
];

const filters = ["Tất cả", "Java Web", "C# Application", "AI & Research"] as const;

function ArrowIcon() {
  return <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" /></svg>;
}

function ProjectCard({ project, index, onOpen }: { project: Project; index: number; onOpen: () => void }) {
  return (
    <button className={`project-card accent-${project.accent}`} onClick={onOpen} type="button" aria-label={`Xem chi tiết ${project.title}`}>
      <div className="project-visual" aria-hidden="true"><span>{String(index + 1).padStart(2, "0")}</span><i /><i /><i /></div>
      <div className="project-card-content">
        <div className="project-card-topline"><span>{project.semester}</span><span className="project-arrow"><ArrowIcon /></span></div>
        <p className="project-label">{project.label}</p>
        <h3>{project.title}</h3>
        <p className="project-summary">{project.summary}</p>
        <div className="tag-row">{project.stack.slice(0, 4).map((tag) => <span className="tag" key={tag}>{tag}</span>)}</div>
        <div className="project-card-footer"><span>{project.category}</span><span className="status-dot"><i />{project.status}</span></div>
      </div>
    </button>
  );
}

export default function Home() {
  const [activeFilter, setActiveFilter] = useState<(typeof filters)[number]>("Tất cả");
  const [activeProject, setActiveProject] = useState<Project | null>(null);
  const [menuOpen, setMenuOpen] = useState(false);
  const closeButton = useRef<HTMLButtonElement>(null);

  const visibleProjects = projects.filter((project) => activeFilter === "Tất cả" || project.category === activeFilter);

  useEffect(() => {
    document.body.style.overflow = activeProject ? "hidden" : "";
    if (activeProject) closeButton.current?.focus();
    const onKeyDown = (event: KeyboardEvent) => { if (event.key === "Escape") setActiveProject(null); };
    window.addEventListener("keydown", onKeyDown);
    return () => { document.body.style.overflow = ""; window.removeEventListener("keydown", onKeyDown); };
  }, [activeProject]);

  const scrollTo = (id: string) => { setMenuOpen(false); document.getElementById(id)?.scrollIntoView({ behavior: "smooth" }); };

  return (
    <main>
      <nav className="site-nav" aria-label="Điều hướng chính">
        <button className="brand" type="button" onClick={() => scrollTo("top")}><span>NTD</span><b>Portfolio</b></button>
        <button className="menu-toggle" type="button" aria-label="Mở menu" aria-expanded={menuOpen} onClick={() => setMenuOpen(!menuOpen)}><span /><span /></button>
        <div className={`nav-links ${menuOpen ? "is-open" : ""}`}>
          <button type="button" onClick={() => scrollTo("projects")}>Projects</button>
          <button type="button" onClick={() => scrollTo("skills")}>Skills</button>
          <button type="button" onClick={() => scrollTo("journey")}>Journey</button>
          <button className="nav-contact" type="button" onClick={() => scrollTo("contact")}>Contact <ArrowIcon /></button>
        </div>
      </nav>

      <section className="hero section-shell" id="top">
        <div className="hero-copy">
          <p className="kicker"><span className="pulse" /> SOFTWARE ENGINEERING PORTFOLIO</p>
          <h1>Nguyễn<br /><em>Tuấn Dũng.</em></h1>
          <p className="hero-description">Tôi xây các ứng dụng từ bài toán nghiệp vụ: Java web, C# desktop, ASP.NET Core product và workflow AI cho chất lượng phần mềm.</p>
          <div className="hero-actions"><button className="button button-primary" type="button" onClick={() => scrollTo("projects")}>Xem project <ArrowIcon /></button><a className="button button-quiet" href="https://github.com/dungng2808" target="_blank" rel="noreferrer">GitHub <ArrowIcon /></a></div>
        </div>
        <aside className="hero-panel" aria-label="Tóm tắt portfolio">
          <div className="panel-heading"><span>PROFILE / 2026</span><i /></div>
          <div className="panel-main"><p className="panel-count">05</p><p>selected<br />projects</p></div>
          <dl className="panel-list"><div><dt>01</dt><dd>Java Web<br /><span>Commerce & operations</span></dd></div><div><dt>02</dt><dd>C# Application<br /><span>WPF & ASP.NET Core</span></dd></div><div><dt>03</dt><dd>AI & Research<br /><span>Java test generation</span></dd></div></dl>
          <div className="panel-footer"><span>FOCUS</span><strong>BUILD SYSTEMS<br />WITH CONTEXT</strong></div>
        </aside>
        <div className="hero-scroll">scroll to explore <span>↓</span></div>
      </section>

      <section className="intro-strip section-shell">
        <p className="section-label">01 / approach</p>
        <div className="intro-grid"><h2>Không chỉ làm tính năng.<br /><span>Hiểu luồng vận hành.</span></h2><div><p>Mỗi project được chọn vì nó thể hiện một bước tiến: bắt đầu từ commerce và ứng dụng desktop, mở rộng sang hệ thống đa vai trò, rồi đến product AI và nghiên cứu testing.</p><p className="muted">Thông tin công nghệ và chức năng bên dưới được đối chiếu từ source code hoặc tài liệu nghiên cứu tương ứng.</p></div></div>
      </section>

      <section className="game-section section-shell" id="gunroll">
        <div className="game-card">
          <div><p className="section-label">Mobile game / iOS</p><h2>Gunroll</h2></div>
          <div>
            <p>Game bắn zombie tự động bối cảnh Việt Nam, làm bằng Unity và C#, do tôi tự phát triển và phát hành trên App Store.</p>
            <p className="muted" lang="en">An auto-shooter survivor game with Vietnamese zombies, developed and published by Nguyễn Tuấn Dũng.</p>
            <div className="game-links">
              <a href="https://apps.apple.com/app/id6830141517" target="_blank" rel="noreferrer">App Store <ArrowIcon /></a>
              <a href="https://dungng2808.github.io/gunroll-site/">Hỗ trợ / Support</a>
              <a href="https://dungng2808.github.io/gunroll-site/privacy.html">Quyền riêng tư / Privacy</a>
            </div>
          </div>
        </div>
      </section>

      <section className="projects-section section-shell" id="projects">
        <div className="section-heading"><div><p className="section-label">02 / selected work</p><h2>Project<br /><span>nổi bật.</span></h2></div><p className="section-note">05 sản phẩm chọn lọc<br />Kì 4 - Kì 9</p></div>
        <div className="filter-row" role="tablist" aria-label="Lọc dự án">{filters.map((filter) => <button key={filter} role="tab" aria-selected={activeFilter === filter} type="button" className={activeFilter === filter ? "active" : ""} onClick={() => setActiveFilter(filter)}>{filter}</button>)}</div>
        <div className="projects-grid">{visibleProjects.map((project) => <ProjectCard key={project.id} project={project} index={projects.indexOf(project)} onOpen={() => setActiveProject(project)} />)}</div>
      </section>

      <section className="skills-section section-shell" id="skills">
        <div className="section-heading"><div><p className="section-label">03 / capabilities</p><h2>Từ source code<br />đến <span>vận hành.</span></h2></div><p className="section-note">Năng lực được hình thành<br />qua các project thực tế.</p></div>
        <div className="skills-grid">
          <article className="skill-block"><span>01</span><h3>Java Web</h3><p>Servlet/JSP, JDBC, SQL Server và Tomcat cho hệ thống commerce và business operation.</p><div><b>Java</b><b>Servlet/JSP</b><b>JDBC</b></div></article>
          <article className="skill-block"><span>02</span><h3>C# Application</h3><p>WPF desktop, Razor Pages và service-oriented application trên .NET 8.</p><div><b>C#</b><b>WPF</b><b>ASP.NET Core</b></div></article>
          <article className="skill-block"><span>03</span><h3>Data & workflow</h3><p>Thiết kế entity, data access, process state và luồng nghiệp vụ có nhiều vai trò.</p><div><b>SQL Server</b><b>EF Core</b><b>Repository</b></div></article>
          <article className="skill-block"><span>04</span><h3>Quality engineering</h3><p>Repository-aware test generation, adaptive repair, coverage, mutation và test smells.</p><div><b>Python</b><b>JaCoCo</b><b>PIT</b></div></article>
        </div>
      </section>

      <section className="journey-section section-shell" id="journey">
        <div className="section-heading"><div><p className="section-label">04 / progression</p><h2>Học qua<br /><span>mỗi hệ thống.</span></h2></div></div>
        <div className="timeline"><article><span>KÌ 4</span><h3>Commerce foundation</h3><p>Java web, catalog, cart, checkout và admin workflow.</p></article><article><span>KÌ 5</span><h3>Business applications</h3><p>Chuỗi cửa hàng đa vai trò và desktop management system.</p></article><article><span>KÌ 8</span><h3>Product engineering</h3><p>DERMORA: product features, AI services và vận hành platform.</p></article><article className="current"><span>KÌ 9</span><h3>Research & testing</h3><p>ARROW: repository context, adaptive repair và test quality metrics.</p></article></div>
      </section>

      <section className="contact-section section-shell" id="contact"><div className="contact-card"><p className="section-label">05 / contact</p><h2>Let's build<br /><em>something useful.</em></h2><p>Sẵn sàng trao đổi về backend, Java web, C# application, software architecture và software quality.</p><a href="https://github.com/dungng2808" target="_blank" rel="noreferrer">github.com/dungng2808 <ArrowIcon /></a></div></section>
      <footer className="site-footer section-shell"><span>© 2026 NTD</span><span>Software Engineering Portfolio</span><button type="button" onClick={() => scrollTo("top")}>Back to top ↑</button></footer>

      {activeProject && <div className="modal-backdrop" role="presentation" onMouseDown={(event) => { if (event.target === event.currentTarget) setActiveProject(null); }}><section className={`project-modal accent-${activeProject.accent}`} role="dialog" aria-modal="true" aria-labelledby="project-modal-title"><button ref={closeButton} className="modal-close" type="button" aria-label="Đóng chi tiết project" onClick={() => setActiveProject(null)}>×</button><p className="section-label">{activeProject.semester} / {activeProject.category}</p><p className="project-label">{activeProject.label}</p><h2 id="project-modal-title">{activeProject.title}</h2><p className="modal-summary">{activeProject.summary}</p><div className="modal-meta"><div><span>Focus</span><strong>{activeProject.focus}</strong></div><div><span>Trạng thái</span><strong>{activeProject.status}</strong></div></div><div className="modal-columns"><div><h3>Điểm kỹ thuật</h3><ul>{activeProject.highlights.map((highlight) => <li key={highlight}>{highlight}</li>)}</ul></div><div><h3>Technology</h3><div className="tag-row modal-tags">{activeProject.stack.map((tag) => <span className="tag" key={tag}>{tag}</span>)}</div></div></div><p className="modal-note">Nội dung được tổng hợp từ source code hoặc tài liệu project; không thêm số liệu chưa được xác nhận.</p></section></div>}
    </main>
  );
}
