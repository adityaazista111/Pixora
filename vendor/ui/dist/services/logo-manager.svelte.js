import futoDark from '../assets/pixora-logo-futo-dark.svg';
import futoLight from '../assets/pixora-logo-futo-light.svg';
import inlineDark from '../assets/pixora-logo-inline-dark.svg';
import inlineLight from '../assets/pixora-logo-inline-light.svg';
import stackedDark from '../assets/pixora-logo-stacked-dark.svg';
import stackedLight from '../assets/pixora-logo-stacked-light.svg';
import icon from '../assets/pixora-logo.svg';
import { Theme } from '../index.js';
const defaultLogos = {
    stacked: {
        light: stackedLight,
        dark: stackedDark,
    },
    unstacked: {
        light: inlineLight,
        dark: inlineDark,
    },
    stacked_futo: {
        light: futoLight,
        dark: futoDark,
    },
    icon,
};
class LogoManager {
    logos = $state(defaultLogos);
    getLogo(variant, theme) {
        switch (variant) {
            case 'stacked': {
                return this.logos.stacked[theme];
            }
            case 'inline': {
                return this.logos.unstacked[theme];
            }
            case 'stacked-futo': {
                return this.logos.stacked_futo[theme];
            }
            default: {
                return this.logos.icon;
            }
        }
    }
    setLogo(logos) {
        this.logos = logos;
    }
    resetLogos() {
        this.logos = defaultLogos;
    }
}
export const logoManager = new LogoManager();
