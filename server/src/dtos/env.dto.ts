import z from 'zod';
import { PixoraEnvironmentSchema, LogFormatSchema, LogLevelSchema } from 'src/enum.js';
import { IsIPRange } from 'src/validation.js';

// TODO import from sql-tools once the swagger plugin supports external enums
enum DatabaseSslMode {
  Disable = 'disable',
  Allow = 'allow',
  Prefer = 'prefer',
  Require = 'require',
  VerifyFull = 'verify-full',
}

const DatabaseSslModeSchema = z.enum(DatabaseSslMode).describe('Database SSL mode').meta({ id: 'DatabaseSslMode' });
const absolutePath = z.string().regex(/^\//, 'Must be an absolute path').optional();
/**
Treat certain strings as booleans and coerce them to boolean
Ideal for environment variables that are strings but should be treated as booleans
@docs https://zod.dev/api?id=stringbool
*/
const stringBool = z.stringbool();

const trustedProxiesSchema = z
  .string()
  .optional()
  .transform((s) =>
    s
      ? s
          .split(',')
          .map((x) => x.trim())
          .filter(Boolean)
      : undefined,
  )

  .pipe(z.union([z.undefined(), IsIPRange({ requireCIDR: false })]));

export const EnvSchema = z
  .object({
    PIXORA_API_METRICS_PORT: z.coerce.number().int().optional(),
    PIXORA_BUILD_DATA: z.string().optional(),
    PIXORA_BUILD: z.string().optional(),
    PIXORA_BUILD_URL: z.string().optional(),
    PIXORA_BUILD_IMAGE: z.string().optional(),
    PIXORA_BUILD_IMAGE_URL: z.string().optional(),
    PIXORA_CONFIG_FILE: z.string().optional(),
    PIXORA_HELMET_FILE: z.string().optional(),
    PIXORA_ENV: PixoraEnvironmentSchema.optional(),
    PIXORA_HOST: z.string().optional(),
    PIXORA_IGNORE_MOUNT_CHECK_ERRORS: stringBool.optional(),
    PIXORA_LOG_LEVEL: LogLevelSchema.optional(),
    PIXORA_LOG_FORMAT: LogFormatSchema.optional(),
    PIXORA_MEDIA_LOCATION: absolutePath,
    PIXORA_MICROSERVICES_METRICS_PORT: z.coerce.number().int().optional(),
    PIXORA_ALLOW_EXTERNAL_PLUGINS: stringBool.optional(),
    PIXORA_PLUGINS_INSTALL_FOLDER: absolutePath,
    PIXORA_PORT: z.coerce.number().int().optional(),
    PIXORA_REPOSITORY: z.string().optional(),
    PIXORA_REPOSITORY_URL: z.string().optional(),
    PIXORA_SOURCE_REF: z.string().optional(),
    PIXORA_SOURCE_COMMIT: z.string().optional(),
    PIXORA_SOURCE_URL: z.string().optional(),
    PIXORA_TELEMETRY_INCLUDE: z.string().optional(),
    PIXORA_TELEMETRY_EXCLUDE: z.string().optional(),
    PIXORA_THIRD_PARTY_SOURCE_URL: z.string().optional(),
    PIXORA_THIRD_PARTY_BUG_FEATURE_URL: z.string().optional(),
    PIXORA_THIRD_PARTY_DOCUMENTATION_URL: z.string().optional(),
    PIXORA_THIRD_PARTY_SUPPORT_URL: z.string().optional(),
    PIXORA_ALLOW_SETUP: stringBool.optional(),
    PIXORA_TRUSTED_PROXIES: trustedProxiesSchema,
    PIXORA_WORKERS_INCLUDE: z.string().optional(),
    PIXORA_WORKERS_EXCLUDE: z.string().optional(),
    DB_DATABASE_NAME: z.string().optional(),
    DB_HOSTNAME: z.string().optional(),
    DB_PASSWORD: z.string().optional(),
    DB_PORT: z.coerce.number().int().optional(),
    DB_SKIP_MIGRATIONS: stringBool.optional(),
    DB_SSL_MODE: DatabaseSslModeSchema.optional(),
    DB_URL: z.string().optional(),
    DB_USERNAME: z.string().optional(),
    DB_VECTOR_EXTENSION: z.enum(['pgvector', 'vectorchord']).optional(),
    NO_COLOR: z.string().optional(),
    REDIS_HOSTNAME: z.string().optional(),
    REDIS_PORT: z.coerce.number().int().optional(),
    REDIS_DBINDEX: z.coerce.number().int().optional(),
    REDIS_USERNAME: z.string().optional(),
    REDIS_PASSWORD: z.string().optional(),
    REDIS_SOCKET: z.string().optional(),
    REDIS_URL: z.string().optional(),
  })
  .meta({ id: 'EnvDto' });
