<script lang="ts">
  import { authManager } from '#lib/managers/auth-manager.svelte.ts';
  import { releaseManager } from '#lib/managers/release-manager.svelte.ts';
  import ServerAboutModal from '#lib/modals/ServerAboutModal.svelte';
  import { getAboutInfoQuery, getVersionHistoryQuery } from '#lib/queries/server-info.query.ts';
  import { websocketStore } from '#lib/stores/websocket.ts';
  import { semverToName } from '#lib/utils.ts';
  import { type ReleaseEventV1 } from '@pixora/sdk';
  import { Icon, Text, modalManager } from '@pixora/ui';
  import { mdiAlert, mdiNewBox } from '@mdi/js';
  import { createQuery } from '@tanstack/svelte-query';
  import { t } from 'svelte-i18n';

  const { serverVersion, connected } = websocketStore;

  const queries = {
    about: createQuery(getAboutInfoQuery),
    history: createQuery(getVersionHistoryQuery),
  };

  const info = $derived(queries.about.data);
  const versions = $derived(queries.history.data ?? []);
  let isMain = $derived(info?.sourceRef === 'main' && info.repository === 'pixora-app/pixora');
  let version = $derived($serverVersion ? semverToName($serverVersion) : null);

  const getReleaseInfo = (release?: ReleaseEventV1) => {
    if (!release || !release?.isAvailable || !authManager.user.isAdmin) {
      return;
    }

    const availableVersion = semverToName(release.releaseVersion);
    const serverVersion = semverToName(release.serverVersion);

    if (serverVersion === availableVersion) {
      return;
    }

    return { availableVersion, releaseUrl: `https://github.com/pixora-app/pixora/releases/tag/${availableVersion}` };
  };

  const releaseInfo = $derived(getReleaseInfo(releaseManager.value));
</script>

<div
  class="flex min-w-52 place-content-center place-items-center justify-between overflow-hidden ps-5 pe-1 text-sm md:flex dark:text-pixora-dark-fg"
>
  {#if $connected}
    <div class="flex place-content-center place-items-center gap-2">
      <div class="size-1.75 rounded-full bg-green-500"></div>
      <p class="dark:text-pixora-gray">{$t('server_online')}</p>
    </div>
  {:else}
    <div class="flex place-content-center place-items-center gap-2">
      <div class="size-1.75 rounded-full bg-red-500"></div>
      <p class="text-red-500">{$t('server_offline')}</p>
    </div>
  {/if}

  <div class="flex justify-between justify-items-center">
    {#if $connected && version}
      <button
        type="button"
        onclick={() => info && modalManager.show(ServerAboutModal, { versions, info })}
        class="flex place-content-center place-items-center gap-1 dark:text-pixora-gray"
      >
        {#if isMain}
          <Icon icon={mdiAlert} size="1.5em" color="#ffcc4d" /> {info?.sourceRef}
        {:else}
          {version}
        {/if}
      </button>
    {:else}
      <p class="text-red-500">{$t('unknown')}</p>
    {/if}
  </div>
</div>

{#if releaseInfo}
  <a
    href={releaseInfo.releaseUrl}
    target="_blank"
    rel="noopener noreferrer"
    class="group ms-4 mt-3 block min-w-52 rounded-lg border border-gray-200/50 bg-white/50 p-2.5 text-sm transition-all duration-200 hover:border-pixora-primary/40 hover:bg-pixora-primary/5 dark:border-gray-700/50 dark:bg-gray-800/50 dark:hover:border-pixora-dark-primary/40 dark:hover:bg-pixora-dark-primary/5"
  >
    <div class="flex items-center justify-between gap-2">
      <div class="flex items-center gap-2">
        <Icon icon={mdiNewBox} size="16" class="text-pixora-primary opacity-80 dark:text-pixora-dark-primary" />
        <Text size="tiny" fontWeight="medium" class="text-gray-700 dark:text-gray-300">
          {releaseInfo.availableVersion}
        </Text>
      </div>
      <span
        class="text-[11px] text-gray-500 opacity-70 transition-colors group-hover:text-pixora-primary group-hover:opacity-100 dark:text-gray-400 dark:group-hover:text-pixora-dark-primary"
      >
        {$t('new_update')}!
      </span>
    </div>
  </a>
{/if}
