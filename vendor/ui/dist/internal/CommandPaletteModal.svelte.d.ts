import { type CommandPaletteTranslations } from '../services/command-palette-manager.svelte.js';
import type { ActionEvent } from '../types.js';
type Props = {
    onClose: (actionEvent?: ActionEvent) => void;
    translations?: CommandPaletteTranslations;
    initialQuery?: string;
};
declare const CommandPaletteModal: import("svelte").Component<Props, {}, "">;
type CommandPaletteModal = ReturnType<typeof CommandPaletteModal>;
export default CommandPaletteModal;
