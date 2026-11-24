import type { Snippet } from 'svelte';
type Props = {
    src: string;
    srcset?: string;
    width?: number | string;
    height?: number | string;
    alt?: string;
    caption?: Snippet;
    title?: string;
    class?: string;
    priority?: boolean;
};
declare const Image: import("svelte").Component<Props, {}, "">;
type Image = ReturnType<typeof Image>;
export default Image;
