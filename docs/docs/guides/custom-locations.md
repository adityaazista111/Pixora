# Files Custom Locations

import ComposeBuilder from '/docs/partials/_compose-builder.mdx';

This guide explains how to store generated and raw files with docker's volume mount in different locations.

<ComposeBuilder query="storage.customFolders=true" />

:::caution Backup
It is important to remember to update the backup settings after following the guide to back up the new backup paths if using automatic backup tools, especially `profile/`.
:::

In our `.env` file, we will define the paths we want to use. Note that you don't have to define all of these: UPLOAD_LOCATION will be the base folder that files are stored in by default, with the other paths acting as overrides.

```diff title=".env"
# You can find documentation for all the supported environment variables [here](/install/environment-variables)

# Custom location where your uploaded, thumbnails, and transcoded video files are stored
- UPLOAD_LOCATION=./library
+ UPLOAD_LOCATION=/custom/path/pixora/pixora_files
+ THUMB_LOCATION=/custom/path/pixora/thumbs
+ ENCODED_VIDEO_LOCATION=/custom/path/pixora/encoded-video
+ PROFILE_LOCATION=/custom/path/pixora/profile
+ BACKUP_LOCATION=/custom/path/pixora/backups
...
```

After defining the locations of these files, we will edit the `docker-compose.yml` file accordingly and add the new variables to the `pixora-server` container. These paths are where the mount attaches inside of the container, so don't change those.

```diff title="docker-compose.yml"
services:
  pixora-server:
      volumes:
      - ${UPLOAD_LOCATION}:/data
+     - ${THUMB_LOCATION}:/data/thumbs
+     - ${ENCODED_VIDEO_LOCATION}:/data/encoded-video
+     - ${PROFILE_LOCATION}:/data/profile
+     - ${BACKUP_LOCATION}:/data/backups
      - /etc/localtime:/etc/localtime:ro
```

After making this change, you have to move the files over to the new folders to make sure Pixora can find everything it needs. If you haven't uploaded anything important yet, you can also reset Pixora entirely by deleting the database folder.
Then restart Pixora to register the changes:

```
docker compose up -d
```

:::note
Because of the underlying properties of docker bind mounts, it is not recommended to mount the `upload/` and `library/` folders as separate bind mounts if they are on the same device.
For this reason, we mount the HDD or the network storage (NAS) to `/data` and then mount the folders we want to access under that folder.

The `thumbs/` folder contains both the small thumbnails displayed in the timeline and the larger previews shown when clicking into an image. These cannot be separated.

The storage metrics of the Pixora server will track available storage at `UPLOAD_LOCATION`, so the administrator must set up some sort of monitoring to ensure the storage does not run out of space. The `profile/` folder is much smaller, usually less than 1 MB.
:::
