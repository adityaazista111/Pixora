<script lang="ts">
  import GithubLink from '../GithubLink/GithubLink.svelte';
  import Link from '../Link/Link.svelte';
  import { parseGithubLink } from '../../utilities/common.js';
  import type { Snippet } from 'svelte';

  type Props = {
    href: string;
    title?: string;
    children?: Snippet;
  };

  const { href, title, children }: Props = $props();

  const github = $derived(children ? undefined : parseGithubLink(href));
</script>

{#if github}
  <GithubLink {...github} {title} />
{:else}
  <Link {href} {title} {children} />
{/if}
