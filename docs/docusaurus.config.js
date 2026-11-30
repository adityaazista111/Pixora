// @ts-check
// Note: type annotations allow type checking and IDEs autocompletion

const prism = require('prism-react-renderer');

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Pixora',
  tagline: 'Self-hosted photo and video management solution',
  url: 'https://docs.pixora.local',
  baseUrl: '/',
  onBrokenLinks: 'throw',
  favicon: 'img/favicon.png',

  // GitHub pages deployment config.
  // If you aren't using GitHub pages, you don't need these.
  organizationName: 'pixora-app', // Usually your GitHub org/user name.
  projectName: 'pixora', // Usually your repo name.
  deploymentBranch: 'main',
  // Even if you don't use internalization, you can use this field to set useful
  // metadata like html lang. For example, if your site is Chinese, you may want
  // to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  // Mermaid diagrams
  markdown: {
    mermaid: true,
    hooks: {
      onBrokenMarkdownLinks: 'warn',
    },
  },
  themes: ['@docusaurus/theme-mermaid'],

  plugins: [
    async function myPlugin(context, options) {
      return {
        name: 'docusaurus-tailwindcss',
        configurePostCss(postcssOptions) {
          // Appends TailwindCSS and AutoPrefixer.
          postcssOptions.plugins.push(require('tailwindcss'));
          postcssOptions.plugins.push(require('autoprefixer'));
          return postcssOptions;
        },
      };
    },
    require.resolve('docusaurus-lunr-search'),
  ],
  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          showLastUpdateAuthor: true,
          showLastUpdateTime: true,
          routeBasePath: '/',

          sidebarPath: require.resolve('./sidebars.js'),
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl: 'https://github.com/pixora-app/pixora/tree/main/docs/',
        },
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      docs: {
        sidebar: {
          autoCollapseCategories: false,
        },
      },
      tableOfContents: {
        minHeadingLevel: 2,
        maxHeadingLevel: 4,
      },
      navbar: {
        logo: {
          alt: 'Pixora Logo',
          src: 'img/pixora-logo-inline-light.png',
          srcDark: 'img/pixora-logo-inline-dark.png',
          className: 'rounded-none',
        },
        items: [
          {
            type: 'custom-versionSwitcher',
            position: 'right',
          },
          {
            href: 'https://pixora.local/',
            position: 'right',
            label: 'Home',
          },
          {
            href: 'https://github.com/pixora-app/pixora',
            label: 'GitHub',
            position: 'right',
          },
          {
            type: 'html',
            position: 'right',
            value:
              '<a href="https://buy.pixora.local" target="_blank" class="no-underline hover:no-underline"><button class="buy-button bg-pixora-primary dark:bg-pixora-dark-primary text-white dark:text-black rounded-xl">Buy Pixora</button></a>',
          },
        ],
      },
      footer: {
        style: 'light',
        links: [
          {
            title: 'Download',
            items: [
              {
                label: 'Android',
                href: 'https://get.pixora.local/android',
              },
              {
                label: 'iOS',
                href: 'https://get.pixora.local/ios',
              },
              {
                label: 'Server',
                href: 'https://pixora.local/download',
              },
            ],
          },
          {
            title: 'Company',
            items: [
              {
                label: 'FUTO',
                href: 'https://futo.tech/',
              },
              {
                label: 'Purchase',
                href: 'https://buy.pixora.local/',
              },
              {
                label: 'Merch',
                href: 'https://pixora.store/',
              },
            ],
          },
          {
            title: 'Sites',
            items: [
              {
                label: 'Home',
                href: 'https://pixora.local',
              },
              {
                label: 'My Pixora',
                href: 'https://my.pixora.local/',
              },
              {
                label: 'Awesome Pixora',
                href: 'https://awesome.pixora.local/',
              },
              {
                label: 'Pixora API',
                href: 'https://api.pixora.local/',
              },
              {
                label: 'Pixora Data',
                href: 'https://data.pixora.local/',
              },
              {
                label: 'Pixora Datasets',
                href: 'https://datasets.pixora.local/',
              },
            ],
          },
          {
            title: 'Miscellaneous',
            items: [
              {
                label: 'Roadmap',
                href: 'https://pixora.local/roadmap',
              },
              {
                label: 'Cursed Knowledge',
                href: 'https://pixora.local/cursed-knowledge',
              },
              {
                label: 'Privacy Policy',
                href: 'https://pixora.local/privacy-policy',
              },
            ],
          },
          {
            title: 'Social',
            items: [
              {
                label: 'GitHub',
                href: 'https://github.com/pixora-app/pixora',
              },
              {
                label: 'YouTube',
                href: 'https://www.youtube.com/@pixora-app',
              },
              {
                label: 'Discord',
                href: 'https://discord.pixora.local',
              },
              {
                label: 'Reddit',
                href: 'https://www.reddit.com/r/pixora/',
              },
            ],
          },
        ],
        copyright: `Pixora is available as open source under the terms of the GNU AGPL v3 License.`,
      },
      prism: {
        theme: prism.themes.github,
        darkTheme: prism.themes.dracula,
        additionalLanguages: ['sql', 'diff', 'bash', 'powershell', 'nginx'],
      },
      image: 'img/feature-panel.png',
    }),
};

module.exports = config;
