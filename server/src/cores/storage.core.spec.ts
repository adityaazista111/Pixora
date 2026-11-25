import { vitest } from 'vitest';
import { StorageCore } from 'src/cores/storage.core.js';

vitest.mock('src/constants', () => ({
  IWorker: 'IWorker',
}));

describe('StorageCore', () => {
  describe('isPixoraPath', () => {
    beforeAll(() => {
      StorageCore.setMediaLocation('/photos');
    });

    it('should return true for APP_MEDIA_LOCATION path', () => {
      const pixoraPath = '/photos';
      expect(StorageCore.isPixoraPath(pixoraPath)).toBe(true);
    });

    it('should return true for paths within the APP_MEDIA_LOCATION', () => {
      const pixoraPath = '/photos/new/';
      expect(StorageCore.isPixoraPath(pixoraPath)).toBe(true);
    });

    it('should return false for paths outside the APP_MEDIA_LOCATION and same starts', () => {
      const nonPixoraPath = '/photos_new';
      expect(StorageCore.isPixoraPath(nonPixoraPath)).toBe(false);
    });

    it('should return false for paths outside the APP_MEDIA_LOCATION', () => {
      const nonPixoraPath = '/some/other/path';
      expect(StorageCore.isPixoraPath(nonPixoraPath)).toBe(false);
    });
  });
});
