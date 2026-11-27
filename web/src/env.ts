import { defineEnvVars } from '@sveltejs/kit/env';

export const variables = defineEnvVars({
  PUBLIC_PIXORA_BUY_HOST: { public: true, static: true },
  PUBLIC_PIXORA_PAY_HOST: { public: true, static: true },
});
