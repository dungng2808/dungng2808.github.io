"use client";

import { useEffect, useState } from "react";

type Project = {
  id: string;
  title: string;
  shortTitle: string;
  semester: string;
  category: string;
  eyebrow: string;
  summary: string;
  role: string;
  stack: string[];
  highlights: string[];
  status: "Hoàn thiện" | "Đang phát triển" | "Case study";
  accent: string;
};

const projects: Project[] = [
  {
    id: "prn232",
    title: "PRN232 Lab 2.2",
    shortTitle: "Ngoại khóa đa vai trò",
    semester: "Kì 8",
    category: "Backend · Multi-client",
    eyebrow: "Featured 01",
    summary:
      "Nền tảng quản lý hoạt động ngoại khóa với Web API làm trung tâm và các client MVC, WPF cùng HTML.",
    role: "Backend, phân quyền và tích hợp client",
    stack: [".NET 8", "ASP.NET Core", "JWT", "Identity", "EF Core", "WPF", "MVC"],
    highlights: [
      "4 role Admin, Staff, Organizer và Student với profile mapping.",
      "Quản lý vòng đời hoạt động, đăng ký và trạng thái duyệt.",
      "Audit log, soft delete, validation và chatbot admin.",
    ],
    status: "Đang phát triển",
    accent: "cyan",
  },
  {
    id: "dermora",
    title: "DERMORA",
    shortTitle: "Skincare cá nhân hóa",
    semester: "Kì 8",
    category: "Product · AI · Full-stack",
    eyebrow: "Featured 02",
    summary:
      "Sản phẩm skincare cá nhân hóa kết hợp đánh giá da, routine, sản phẩm và hệ thống quản trị.",
    role: "Backend module và product features",
    stack: [".NET 8", "Razor Pages", "EF Core", "SQL Server", "AI", "Docker"],
    highlights: [
      "Luồng đánh giá da và gợi ý sản phẩm/routine.",
      "AI service routing, OpenCV và lưu trữ hình ảnh.",
      "Subscription, affiliate, admin dashboard, notification và CI/CD.",
    ],
    status: "Đang phát triển",
    accent: "lime",
  },
  {
    id: "manager-clinic",
    title: "ManagerClinic",
    shortTitle: "Quản lý phòng khám",
    semester: "Kì 8",
    category: "Backend · API",
    eyebrow: "Featured 03",
    summary:
      "Hệ thống quản lý phòng khám gồm API, web client và WPF client cho bệnh nhân, bác sĩ và lịch hẹn.",
    role: "Backend architecture và service-layer clients",
    stack: [".NET 8", "Web API", "EF Core", "OData", "JWT", "WPF", "MVC"],
    highlights: [
      "Quản lý bệnh nhân, bác sĩ, dịch vụ y tế và lịch hẹn.",
      "Tách Domain, Application, Infrastructure và API.",
      "OData, DTO, AutoMapper, FluentValidation và repository.",
    ],
    status: "Hoàn thiện",
    accent: "violet",
  },
  {
    id: "library-api",
    title: "LibraryApi_4Layers",
    shortTitle: "Library API",
    semester: "Kì 8",
    category: "Supporting · Architecture",
    eyebrow: "Supporting 01",
    summary:
      "API quản lý thư viện được tổ chức theo mô hình 4 lớp, tập trung vào nghiệp vụ mượn và trả sách.",
    role: "Thiết kế API và application services",
    stack: ["ASP.NET Core", "Clean Architecture", "EF Core", "DTO", "Repository"],
    highlights: [
      "Books, authors, readers và borrowing workflow.",
      "Service, repository, Unit of Work và mapping tách biệt.",
      "Result/DTO giúp contract của API rõ ràng hơn.",
    ],
    status: "Hoàn thiện",
    accent: "orange",
  },
  {
    id: "chain-stores",
    title: "ChainStoresSalesManagement",
    shortTitle: "Quản lý chuỗi cửa hàng",
    semester: "Kì 7",
    category: "Supporting · Domain",
    eyebrow: "Supporting 02",
    summary:
      "Case study quản lý chuỗi cửa hàng với domain lớn, nhiều nghiệp vụ sản phẩm, kho, đơn hàng và hoàn trả.",
    role: "Domain modelling và cấu trúc application",
    stack: [".NET 8", "ASP.NET Core MVC", "Layered Architecture", "SQL Server"],
    highlights: [
      "Domain shop/admin với sản phẩm, biến thể, serial và tồn kho.",
      "Nghiệp vụ order, purchase, restock, return và payment.",
      "BusinessObjects, DataAccessObjects, Repositories và Services tách lớp.",
    ],
    status: "Case study",
    accent: "pink",
  },
];

const filters = ["Tất cả", "Backend", "Product", "Architecture", "Domain"];

function ProjectCard({ project, onOpen }: { project: Project; onOpen: () => void }) {
  return (
    <button className={`project-card accent-${project.accent}`} onClick={onOpen} type="button">
      <div className="project-card-topline">
        <span>{project.eyebrow}</span>
        <span className="project-arrow" aria-hidden="true">↗</span>
      </div>
      <div className="project-card-title-row">
        <div>
          <p className="project-semester">{project.semester}</p>
          <h3>{project.title}</h3>
        </div>
        <span className="project-mark" aria-hidden="true">{project.shortTitle.slice(0, 2).toUpperCase()}</span>
      </div>
      <p className="project-summary">{project.summary}</p>
      <div className="tag-row">
        {project.stack.slice(0, 4).map((tag) => <span className="tag" key={tag}>{tag}</span>)}
      </div>
      <div className="project-card-footer">
        <span>{project.category}</span>
        <span className="status-dot"><i />{project.status}</span>
      </div>
    </button>
  );
}

export default function Home() {
  const [activeFilter, setActiveFilter] = useState("Tất cả");
  const [activeProject, setActiveProject] = useState<Project | null>(null);
  const [menuOpen, setMenuOpen] = useState(false);

  const visibleProjects = projects.filter((project) => {
    if (activeFilter === "Tất cả") return true;
    return project.category.toLowerCase().includes(activeFilter.toLowerCase());
  });

  useEffect(() => {
    document.body.style.overflow = activeProject ? "hidden" : "";
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") setActiveProject(null);
    };
    window.addEventListener("keydown", onKeyDown);
    return () => {
      document.body.style.overflow = "";
      window.removeEventListener("keydown", onKeyDown);
    };
  }, [activeProject]);

  const scrollTo = (id: string) => {
    setMenuOpen(false);
    document.getElementById(id)?.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <main>
      <div className="noise" aria-hidden="true" />
      <nav className="site-nav" aria-label="Điều hướng chính">
        <button className="brand" type="button" onClick={() => scrollTo("top")}>
          <span className="brand-bracket">[</span> portfolio<span className="brand-dot">.</span><span className="brand-bracket">]</span>
        </button>
        <button className="menu-toggle" type="button" aria-label="Mở menu" aria-expanded={menuOpen} onClick={() => setMenuOpen(!menuOpen)}>☰</button>
        <div className={`nav-links ${menuOpen ? "is-open" : ""}`}>
          <button type="button" onClick={() => scrollTo("projects")}>Dự án</button>
          <button type="button" onClick={() => scrollTo("skills")}>Năng lực</button>
          <button type="button" onClick={() => scrollTo("journey")}>Hành trình</button>
          <button className="nav-contact" type="button" onClick={() => scrollTo("contact")}>Liên hệ <span>↗</span></button>
        </div>
      </nav>

      <section className="hero section-shell" id="top">
        <div className="hero-copy">
          <p className="kicker"><span className="pulse" /> đang xây nền tảng backend</p>
          <h1>Xây hệ thống<br /><em>có lý do.</em></h1>
          <p className="hero-description">Portfolio của một developer đang học cách biến bài toán thật thành API rõ ràng, kiến trúc bền vững và sản phẩm có thể sử dụng.</p>
          <div className="hero-actions">
            <button className="button button-primary" type="button" onClick={() => scrollTo("projects")}>Xem dự án <span>↓</span></button>
            <button className="button button-quiet" type="button" onClick={() => scrollTo("contact")}>Kết nối <span>↗</span></button>
          </div>
        </div>
        <div className="hero-console" aria-label="Tóm tắt năng lực">
          <div className="console-top"><span className="console-lights"><i /><i /><i /></span><span>profile.json</span><span>⌘ K</span></div>
          <div className="console-body">
            <p><span className="code-muted">01</span> <span className="code-purple">const</span> <span className="code-cyan">developer</span> = {'{'}</p>
            <p className="indent"><span className="code-key">focus</span>: <span className="code-string">&quot;Backend systems&quot;</span>,</p>
            <p className="indent"><span className="code-key">stack</span>: [</p>
            <p className="indent2"><span className="code-string">&quot;.NET&quot;</span>, <span className="code-string">&quot;C#&quot;</span>, <span className="code-string">&quot;SQL&quot;</span>,</p>
            <p className="indent2"><span className="code-string">&quot;API design&quot;</span>, <span className="code-string">&quot;Clean Arch&quot;</span></p>
            <p className="indent">],</p>
            <p className="indent"><span className="code-key">mindset</span>: <span className="code-string">&quot;Keep learning&quot;</span>,</p>
            <p className="indent"><span className="code-key">location</span>: <span className="code-string">&quot;Vietnam&quot;</span></p>
            <p>{'}'}<span className="cursor">_</span></p>
          </div>
          <div className="console-bottom"><span>● available for learning</span><span>v1.0.0</span></div>
        </div>
        <div className="hero-scroll">scroll để khám phá <span>↓</span></div>
      </section>

      <section className="intro-strip section-shell">
        <p className="section-label">01 / định hướng</p>
        <div className="intro-grid">
          <h2>Không chỉ viết code.<br /><span>Hiểu hệ thống.</span></h2>
          <div><p>Điểm mình muốn thể hiện qua portfolio này là cách mình suy nghĩ: từ domain và dữ liệu, đến API, quyền truy cập, client và trải nghiệm người dùng.</p><p className="muted">Mỗi project là một mốc học tập — được chọn vì nó cho thấy một năng lực cụ thể.</p></div>
        </div>
      </section>

      <section className="projects-section section-shell" id="projects">
        <div className="section-heading"><div><p className="section-label">02 / project archive</p><h2>Những thứ đã <span>build.</span></h2></div><p className="section-note">5 project chọn lọc<br />từ Kì 7 → Kì 8</p></div>
        <div className="filter-row" role="tablist" aria-label="Lọc dự án">{filters.map((filter) => <button key={filter} type="button" className={activeFilter === filter ? "active" : ""} onClick={() => setActiveFilter(filter)}>{filter}</button>)}</div>
        <div className="projects-grid">{visibleProjects.map((project) => <ProjectCard key={project.id} project={project} onOpen={() => setActiveProject(project)} />)}</div>
      </section>

      <section className="skills-section section-shell" id="skills">
        <div className="section-heading"><div><p className="section-label">03 / toolkit</p><h2>Năng lực đang <span>lớn lên.</span></h2></div><p className="section-note">Không chỉ là danh sách<br />công nghệ.</p></div>
        <div className="skills-grid">
          <div className="skill-block"><span className="skill-number">01</span><h3>Backend & API</h3><p>Thiết kế endpoint, service layer và luồng nghiệp vụ rõ ràng.</p><div className="skill-pills"><span>.NET 8</span><span>ASP.NET Core</span><span>C#</span><span>REST API</span></div></div>
          <div className="skill-block"><span className="skill-number">02</span><h3>Data & security</h3><p>Tổ chức dữ liệu, authentication và permission theo vai trò.</p><div className="skill-pills"><span>EF Core</span><span>SQL Server</span><span>JWT</span><span>Identity</span></div></div>
          <div className="skill-block"><span className="skill-number">03</span><h3>Architecture</h3><p>Tách trách nhiệm để code dễ đọc, test và thay đổi hơn.</p><div className="skill-pills"><span>Clean Arch</span><span>Repository</span><span>DTO</span><span>Validation</span></div></div>
          <div className="skill-block"><span className="skill-number">04</span><h3>Client thinking</h3><p>Hiểu API không đứng một mình — nó cần phục vụ nhiều client.</p><div className="skill-pills"><span>MVC</span><span>WPF</span><span>Razor</span><span>Angular</span></div></div>
        </div>
      </section>

      <section className="journey-section section-shell" id="journey">
        <div className="section-heading"><div><p className="section-label">04 / learning journey</p><h2>Từ nền tảng đến <span>hệ thống.</span></h2></div></div>
        <div className="timeline">
          <div className="timeline-item"><span className="timeline-kicker">Kì 4</span><h3>Học cách sản phẩm bắt đầu</h3><p>Web, Java, IoT và những bài toán đầu tiên về dữ liệu, giao diện và hành vi hệ thống.</p></div>
          <div className="timeline-item"><span className="timeline-kicker">Kì 5–6</span><h3>Học cách ứng dụng vận hành</h3><p>C# application, database và các project nhóm giúp kết nối code với nghiệp vụ.</p></div>
          <div className="timeline-item active"><span className="timeline-kicker">Kì 7</span><h3>Học cách chia hệ thống</h3><p>Layered architecture, domain model, MVC, client-server và những quyết định thiết kế đầu tiên.</p></div>
          <div className="timeline-item current"><span className="timeline-kicker">Kì 8 → nay</span><h3>Học cách xây cho thật</h3><p>Backend API, role-based access, multi-client system, AI features và sản phẩm có thể trình bày.</p></div>
        </div>
      </section>

      <section className="contact-section section-shell" id="contact">
        <div className="contact-card"><p className="section-label">05 / open line</p><h2>Có một bài toán<br /><em>muốn giải?</em></h2><p>Đây là nơi để thay placeholder bằng tên, GitHub và email thật khi portfolio sẵn sàng công bố.</p><div className="contact-links"><a href="mailto:your.email@example.com">your.email@example.com <span>↗</span></a><a href="https://github.com/your-username" target="_blank" rel="noreferrer">github.com/your-username <span>↗</span></a></div></div>
      </section>

      <footer className="site-footer section-shell"><span>© 2026 / portfolio.</span><span>built with intent <i>✦</i></span><button type="button" onClick={() => scrollTo("top")}>back to top ↑</button></footer>

      {activeProject && <div className="modal-backdrop" role="presentation" onMouseDown={(event) => { if (event.target === event.currentTarget) setActiveProject(null); }}><section className={`project-modal accent-${activeProject.accent}`} role="dialog" aria-modal="true" aria-labelledby="project-modal-title"><button className="modal-close" type="button" aria-label="Đóng chi tiết project" onClick={() => setActiveProject(null)}>×</button><p className="section-label">{activeProject.eyebrow} · {activeProject.semester}</p><h2 id="project-modal-title">{activeProject.title}</h2><p className="modal-summary">{activeProject.summary}</p><div className="modal-meta"><div><span>Vai trò / focus</span><strong>{activeProject.role}</strong></div><div><span>Trạng thái</span><strong>{activeProject.status}</strong></div></div><div className="modal-columns"><div><h3>Điểm kỹ thuật</h3><ul>{activeProject.highlights.map((highlight) => <li key={highlight}>{highlight}</li>)}</ul></div><div><h3>Stack</h3><div className="tag-row modal-tags">{activeProject.stack.map((tag) => <span className="tag" key={tag}>{tag}</span>)}</div></div></div><div className="modal-note">Link source/demo sẽ được nối vào sau khi xác nhận repository công khai.</div></section></div>}
    </main>
  );
}
