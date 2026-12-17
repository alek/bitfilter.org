// Rebuilds bft/ from the studio's system file. Run this after changing the bft theme in the studio.
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const studio = resolve(here, '../../system');
const { buildSystem } = await import(resolve(studio, 'studio/lib/build.js'));
console.log(`Built ${buildSystem(resolve(studio, 'systems/instrument'), resolve(here, '../bft'))}`);
