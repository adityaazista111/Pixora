import { readFileSync } from 'node:fs';
import { pixoraCli } from 'src/utils.js';
import { describe, expect, it } from 'vitest';

const pkg = JSON.parse(readFileSync('../packages/cli/package.json', 'utf8'));

describe(`pixora --version`, () => {
  describe('pixora --version', () => {
    it('should print the cli version', async () => {
      const { stdout, stderr, exitCode } = await pixoraCli(['--version']);
      expect(stdout).toEqual(pkg.version);
      expect(stderr).toEqual('');
      expect(exitCode).toBe(0);
    });
  });

  describe('pixora -V', () => {
    it('should print the cli version', async () => {
      const { stdout, stderr, exitCode } = await pixoraCli(['-V']);
      expect(stdout).toEqual(pkg.version);
      expect(stderr).toEqual('');
      expect(exitCode).toBe(0);
    });
  });
});
