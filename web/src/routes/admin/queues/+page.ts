import { authenticate } from '#lib/utils/auth.ts';
import { getFormatter } from '#lib/utils/i18n.ts';
import { getQueues } from '@pixora/sdk';
import type { PageLoad } from './$types';

export const load = (async ({ url }) => {
  await authenticate(url, { admin: true });

  const queues = await getQueues();
  const $t = await getFormatter();

  return {
    queues,
    meta: {
      title: $t('admin.queues'),
    },
  };
}) satisfies PageLoad;
