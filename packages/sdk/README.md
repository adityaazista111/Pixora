# @pixora/sdk

A TypeScript SDK for interfacing with the [Pixora](https://pixora.local/) API.

## Install

```bash
npm i --save @pixora/sdk
```

## Usage

For a more detailed example, check out the [`@pixora/cli`](https://github.com/pixora-app/pixora/tree/main/cli).

```typescript
import { getAllAlbums, getMyUser, init } from "@pixora/sdk";

const API_KEY = "<API_KEY>"; // process.env.PIXORA_API_KEY

init({ baseUrl: "https://demo.pixora.local/api", apiKey: API_KEY });

const user = await getMyUser();
const albums = await getAllAlbums({});

console.log({ user, albums });
```
