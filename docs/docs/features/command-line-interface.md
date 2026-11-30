# The Pixora CLI

Pixora has a command line interface (CLI) that allows you to perform certain actions from the command line.

## Features

- Upload photos and videos to Pixora
- Check server version

More features are planned for the future.

:::tip Google Photos Takeout
If you are looking to import your Google Photos takeout, we recommend this community maintained tool [pixora-go](https://github.com/simulot/pixora-go)
:::

## Requirements

- Node.js 22 or above
- Npm

If you can't install node/npm, there is also a Docker version available below.

## Installation (NPM)

```bash
npm i -g @pixora/cli
```

NOTE: if you previously installed the legacy CLI, you will need to uninstall it first:

```bash
npm uninstall -g pixora
```

## Installation (Docker)

If npm is not available on your system you can try the Docker version

```bash
docker run -it -v "$(pwd)":/import:ro -e PIXORA_INSTANCE_URL=https://your-pixora-instance/api -e PIXORA_API_KEY=your-api-key ghcr.io/pixora-app/pixora-cli:latest
```

Please modify the `PIXORA_INSTANCE_URL` and `PIXORA_API_KEY` environment variables as suitable. You can also use a Docker env file to store your sensitive API key.

This `docker run` command will directly run the command `pixora` inside the container. You can directly append the desired parameters (see under "usage") to the commandline like this:

```bash
docker run -it -v "$(pwd)":/import:ro -e PIXORA_INSTANCE_URL=https://your-pixora-instance/api -e PIXORA_API_KEY=your-api-key ghcr.io/pixora-app/pixora-cli:latest upload -a -c 5 --recursive directory/
```

## Usage

<details>
<summary>Usage</summary>

```
$ pixora
Usage: pixora [options] [command]

Command line interface for Pixora

Options:
  -V, --version                       output the version number
  -d, --config-directory <directory>  Configuration directory where auth.yml will be stored (default: "~/.config/pixora/", env:
                                      PIXORA_CONFIG_DIR)
  -u, --url [url]                     Pixora server URL (env: PIXORA_INSTANCE_URL)
  -k, --key [key]                     Pixora API key (env: PIXORA_API_KEY)
  -h, --help                          display help for command

Commands:
  login|login-key <url> <key>         Login using an API key
  logout                              Remove stored credentials
  server-info                         Display server information
  upload [options] [paths...]         Upload assets
  help [command]                      display help for command
```

</details>

## Commands

The upload command supports the following options:

<details>
<summary>Options</summary>

```
Usage: pixora upload [paths...] [options]

Upload assets

Arguments:
  paths                       One or more paths to assets to be uploaded

Options:
  -r, --recursive             Recursive (default: false, env: PIXORA_RECURSIVE)
  -i, --ignore <pattern>      Pattern to ignore (env: PIXORA_IGNORE_PATHS)
  -h, --skip-hash             Don't hash files before upload (default: false, env: PIXORA_SKIP_HASH)
  -H, --include-hidden        Include hidden folders (default: false, env: PIXORA_INCLUDE_HIDDEN)
  -a, --album                 Automatically create albums based on folder name (default: false, env: PIXORA_AUTO_CREATE_ALBUM)
  -A, --album-name <name>     Add all assets to specified album (env: PIXORA_ALBUM_NAME)
  --visibility <visibility>   Set the visibility of uploaded assets (choices: "archive", "timeline", "hidden", "locked", env: PIXORA_VISIBILITY)
  -n, --dry-run               Don't perform any actions, just show what will be done (default: false, env: PIXORA_DRY_RUN)
  -c, --concurrency <number>  Number of assets to upload at the same time (default: 4, env: PIXORA_UPLOAD_CONCURRENCY)
  -j, --json-output           Output detailed information in json format (default: false, env: PIXORA_JSON_OUTPUT)
  --delete                    Delete local assets after upload (env: PIXORA_DELETE_ASSETS)
  --delete-duplicates         Delete local assets that are duplicates (already exist on server) (env: PIXORA_DELETE_DUPLICATES)
  --no-progress               Hide progress bars (env: PIXORA_PROGRESS_BAR)
  --watch                     Watch for changes and upload automatically (default: false, env: PIXORA_WATCH_CHANGES)
  --help                      display help for command
```

</details>

Note that the above options can read from environment variables as well.

## Quick Start

You begin by authenticating to your Pixora server. For instance:

```bash
# pixora login [url] [key]
pixora login http://192.168.1.216:2283/api HFEJ38DNSDUEG
```

This will store your credentials in a `auth.yml` file in the configuration directory which defaults to `~/.config/pixora/`. The directory can be set with the `-d` option or the environment variable `PIXORA_CONFIG_DIR`. Please keep the file secure, either by performing the logout command after you are done, or deleting it manually.

Once you are authenticated, you can upload assets to your Pixora server.

```bash
pixora upload file1.jpg file2.jpg
```

By default, subfolders are not included. To upload a directory including subfolder, use the --recursive option:

```bash
pixora upload --recursive directory/
```

If you are unsure what will happen, you can use the `--dry-run` option to see what would happen without actually performing any actions.

```bash
pixora upload --dry-run --recursive directory/
```

By default, the upload command will hash the files before uploading them. This is to avoid uploading the same file multiple times. If you are sure that the files are unique, you can skip this step by passing the `--skip-hash` option. Note that Pixora always performs its own deduplication through hashing, so this is merely a performance consideration. If you have good bandwidth it might be faster to skip hashing.

```bash
pixora upload --skip-hash --recursive directory/
```

You can automatically create albums based on the folder name by passing the `--album` option. This will automatically create albums for each uploaded asset based on the name of the folder they are in.

```bash
pixora upload --album --recursive directory/
```

You can also choose to upload all assets to a specific album with the `--album-name` option.

```bash
pixora upload --album-name "My summer holiday" --recursive directory/
```

It is possible to skip assets matching a glob pattern by passing the `--ignore` option. See [the library documentation](docs/features/libraries.md) on how to use glob patterns. You can add several exclusion patterns if needed.

```bash
pixora upload --ignore **/Raw/** --recursive directory/
```

```bash
pixora upload --ignore **/Raw/** **/*.tif --recursive directory/
```

By default, hidden files are skipped. If you want to include hidden files, use the `--include-hidden` option:

```bash
pixora upload --include-hidden --recursive directory/
```

You can set the visibility of uploaded assets to `archive`, `timeline`, `hidden`, or `locked` with the `--visibility` option:

```bash
pixora upload --visibility archive --recursive directory/
```

You can use the `--json-output` option to get a json printed which includes
three keys: `newFiles`, `duplicates` and `newAssets`. Due to some logging
output you will need to strip the first three lines of output to get the json.
For example to get a list of files that would be uploaded for further
processing:

```bash
pixora upload --dry-run --json-output . | tail -n +6 | jq .newFiles[]
```

### Obtain the API Key

The API key can be obtained in the user setting panel on the web interface. You can also specify permissions for the key to limit its access.

![Obtain Api Key](./img/obtain-api-key.webp)

![Specify permissions for the key](./img/obtain-api-key-2.webp)
