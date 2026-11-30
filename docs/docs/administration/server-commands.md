# Server Commands

The `pixora-server` docker image comes preinstalled with an administrative CLI (`pixora-admin`) that supports the following commands:

| Command                    | Description                                                   |
| -------------------------- | ------------------------------------------------------------- |
| `help`                     | Display help                                                  |
| `reset-admin-password`     | Reset the password for the admin user                         |
| `disable-password-login`   | Disable password login                                        |
| `enable-password-login`    | Enable password login                                         |
| `disable-maintenance-mode` | Disable maintenance mode                                      |
| `enable-maintenance-mode`  | Enable maintenance mode                                       |
| `enable-oauth-login`       | Enable OAuth login                                            |
| `disable-oauth-login`      | Disable OAuth login                                           |
| `list-users`               | List Pixora users                                             |
| `grant-admin`              | Grant admin privileges to a user (by email)                   |
| `revoke-admin`             | Revoke admin privileges from a user (by email)                |
| `version`                  | Print Pixora version                                          |
| `change-media-location`    | Change database file paths to align with a new media location |
| `schema-check`             | Verify database migrations and check for schema drift         |

## How to run a command

To run a command, [connect](/guides/docker-help.md#attach-to-a-container) to the `pixora_server` container and then execute the command via `pixora-admin <command>`.

## Examples

Reset Admin Password

```
pixora-admin reset-admin-password
Found Admin:
- ID=e65e6f88-2a30-4dbe-8dd9-1885f4889b53
- OAuth ID=
- Email=admin@example.com
- Name=Pixora Admin
? Please choose a new password (optional) pixora-is-cool
? Invalidate existing sessions? Yes
The admin password has been updated.
```

Disable Password Login

```
pixora-admin disable-password-login
Password login has been disabled.
```

Enable Password Login

```
pixora-admin enable-password-login
Password login has been enabled.
```

Disable Maintenance Mode

```
pixora-admin disable-maintenance-mode
Maintenance mode has been disabled.
```

Enable Maintenance Mode

```
pixora-admin enable-maintenance-mode
Maintenance mode has been enabled.

Log in using the following URL:
https://my.pixora.local/maintenance?token=<token>
```

Enable OAuth login

```
pixora-admin enable-oauth-login
OAuth login has been enabled.
```

Disable OAuth login

```
pixora-admin disable-oauth-login
OAuth login has been disabled.
```

List Users

```
pixora-admin list-users
[
  {
    id: 'e65e6f88-2a30-4dbe-8dd9-1885f4889b53',
    email: 'pixora@example.com',
    name: 'Pixora Admin',
    storageLabel: 'admin',
    externalPath: null,
    profileImagePath: 'upload/profile/e65e6f88-2a30-4dbe-8dd9-1885f4889b53/e65e6f88-2a30-4dbe-8dd9-1885f4889b53.jpg',
    shouldChangePassword: true,
    isAdmin: true,
    createdAt: 2023-07-11T20:12:20.602Z,
    deletedAt: null,
    updatedAt: 2023-09-21T15:42:28.129Z,
    oauthId: '',
  }
]
```

Grant Admin

```
pixora-admin grant-admin
? Please enter the user email:  user@example.com
Admin access has been granted to user@example.com
```

Revoke Admin

```
pixora-admin revoke-admin
? Please enter the user email:  user@example.com
Admin access has been revoked from user@example.com
```

Print Pixora Version

```
pixora-admin version
v1.129.0
```

Change media location

```
pixora-admin change-media-location
? Enter the previous value of PIXORA_MEDIA_LOCATION: /data
? Enter the new value of PIXORA_MEDIA_LOCATION: /my-data
...
  Previous value: /data
  Current value:  /my-data

  Changing database paths from "/data/*" to "/my-data/*"

? Do you want to proceed? [Y/n] y

Database file paths updated successfully! 🎉
...
```

Schema Check

```
pixora-admin schema-check
Migrations are up to date

No schema drift detected
```
