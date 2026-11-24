# @pixora/ui

A component library for [Pixora](https://pixora.local), written in [Svelte](https://svelte.dev).

## Install

```bash
npm i -D @pixora/ui
```

## Usage

Import components from `@pixora/ui`. For example:

```html
<script lang="ts">
  import { Card, CardBody, CardHeader, CardTitle, CardDescription, Heading, Text } from '@pixora/ui';
</script>

<Card>
  <CardHeader>
    <CardTitle>@pixora/ui</CardTitle>
    <CardDescription>A component library</CardDescription>
  </CardHeader>
  <CardBody>
    <Lorem />
  </CardBody>
  <CardFooter>Privacy should not be a luxury</CardFooter>
</Card>
```

## Contributing

PR's are welcome! Also feel free to reach out to the team on [Discord](https://discord.pixora.local).

```
mise install             # install pnpm, npm, etc.
pnpm install             # install deps
pnpm -w watch            # automatically rebuild `@pixora/ui` on changes
cd apps/ui.pixora.local
pnpm start               # view component documentation and examples
```

## Technology

- [Svelte](https://svelte.dev)
- [tailwindcss](https://tailwindcss.com)
- [Material Design icons (@mdi/js)](https://pictogrammers.com/library/mdi/)
