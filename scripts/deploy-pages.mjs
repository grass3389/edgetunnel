#!/usr/bin/env node
// Deploys _worker.js to Cloudflare Pages (advanced mode: _worker.js at the site root).
//
// usage: node scripts/deploy-pages.mjs --name <pages-project> [--branch main] [--create] [--dry-run]
//
// Only _worker.js is staged and uploaded, so repo files (README, tools/, ...) are not
// published as static assets. Pages cannot define Durable Objects, so do=/country=
// exits are unavailable on Pages; everything else works.
// Set ADMIN (and bind KV named KV) in the Pages dashboard, then redeploy so they apply.
//
// Auth: CLOUDFLARE_API_TOKEN + CLOUDFLARE_ACCOUNT_ID, or a `wrangler login` session.
// Wrangler comes from WRANGLER (path to the binary) or `npx wrangler`.
import { execFileSync } from 'node:child_process';
import { copyFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const opt = (k, d) => {
	const i = args.indexOf(`--${k}`);
	return i >= 0 ? args[i + 1] : d;
};
const name = opt('name');
if (!name || name.startsWith('--')) throw new Error('usage: node scripts/deploy-pages.mjs --name <pages-project> [--branch main] [--create] [--dry-run]');
const branch = opt('branch', 'main');
if (!branch || branch.startsWith('--')) throw new Error('usage: --branch needs a value');
const dryRun = args.includes('--dry-run');

const [cmd, ...pre] = process.env.WRANGLER ? [process.env.WRANGLER] : ['npx', 'wrangler'];
const env = { ...process.env, WRANGLER_SEND_METRICS: 'false' };
const run = (a) => execFileSync(cmd, [...pre, ...a], { stdio: 'inherit', env });

if (args.includes('--create') && !dryRun) {
	// Only skip creation when the project is really there; auth/network errors must surface
	const list = execFileSync(cmd, [...pre, 'pages', 'project', 'list', '--json'], { env, encoding: 'utf8' });
	const exists = JSON.parse(list).some(p => (p.name || p['Project Name']) === name);
	if (exists) console.log(`project ${name} already exists, continuing`);
	else run(['pages', 'project', 'create', name, '--production-branch', branch]);
}

const dir = mkdtempSync(path.join(tmpdir(), 'edt-pages-'));
try {
	copyFileSync(path.join(root, '_worker.js'), path.join(dir, '_worker.js'));
	const deploy = ['pages', 'deploy', dir, '--project-name', name, '--branch', branch, '--commit-dirty=true'];
	if (dryRun) {
		console.log(`dry-run: ${cmd} ${[...pre, ...deploy].join(' ')} (staged _worker.js only)`);
	} else {
		run(deploy);
		console.log(`deployed to Pages project ${name} (branch ${branch}); set ADMIN + KV binding in the dashboard if not done, then redeploy`);
	}
} finally {
	rmSync(dir, { recursive: true, force: true });
}
