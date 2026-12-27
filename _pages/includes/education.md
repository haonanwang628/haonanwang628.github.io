# 📖 Educations

<style>
  .edu-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 28px;
    margin-top: 14px;
  }
  .edu-school {
    border-top: 1px solid #e5e5e5;
    padding-top: 16px;
  }
  .edu-logo {
    height: 64px;
    display: flex;
    align-items: center;
  }
  .edu-logo img {
    max-height: 64px;
    max-width: 150px;
    width: auto;
  }
  .edu-when {
    margin-top: 14px;
    font-size: 0.9em;
    color: #666;
  }
  .edu-degree {
    margin-top: 2px;
    font-weight: bold;
    color: #111;
    line-height: 1.4;
  }
  .edu-place {
    margin-top: 6px;
    font-size: 0.95em;
    line-height: 1.5;
  }
  @media (max-width: 800px) {
    .edu-grid { grid-template-columns: 1fr; gap: 20px; }
  }
</style>

<!-- One <div class="edu-school"> block per school, newest first. -->
<div class="edu-grid">

  <div class="edu-school">
    <div class="edu-logo"><img src="images/logo-auburn.webp" alt="Auburn University"></div>
    <div class="edu-when">Aug 2026 – present</div>
    <div class="edu-degree">Ph.D. Student, Computer Science and Software Engineering</div>
    <div class="edu-place"><a href="https://www.auburn.edu/">Auburn University</a>, Auburn, Alabama, USA</div>
  </div>

  <div class="edu-school">
    <div class="edu-logo"><img src="images/logo-jhu.webp" alt="Johns Hopkins University"></div>
    <div class="edu-when">Aug 2023 – Jan 2025</div>
    <div class="edu-degree">M.S.E. in Computer Science</div>
    <div class="edu-place"><a href="https://www.jhu.edu/">Johns Hopkins University</a>, Baltimore, Maryland, USA</div>
  </div>

  <div class="edu-school">
    <div class="edu-logo"><img src="images/logo-lntu.webp" alt="Liaoning Technical University"></div>
    <div class="edu-when">Sep 2019 – Jul 2023</div>
    <div class="edu-degree">B.S. degree, Information and Computer Science and Mathematics</div>
    <div class="edu-place"><a href="https://en.lntu.edu.cn/">Liaoning Technical University</a>, Fuxin, Liaoning, China</div>
  </div>

</div>
