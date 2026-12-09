const { execSync } = require("child_process");
const raw = execSync(
  "npx --yes netlify-cli api getSite --data \"{\\\"site_id\\\":\\\"3912c7f8-f28b-499e-8f92-602310f763d1\\\"}\"",
  { encoding: "utf8", shell: true }
);
const j = JSON.parse(raw);
const bs = j.build_settings || {};
console.log(
  JSON.stringify(
    {
      name: j.name,
      url: j.url,
      ssl_url: j.ssl_url,
      published_deploy: j.published_deploy && {
        branch: j.published_deploy.branch,
        commit_ref: j.published_deploy.commit_ref,
        published_at: j.published_deploy.published_at,
        links: j.published_deploy.links,
      },
      build_settings: {
        provider: bs.provider,
        repo_url: bs.repo_url,
        repo_branch: bs.repo_branch,
        cmd: bs.cmd,
        dir: bs.dir,
      },
    },
    null,
    2
  )
);
