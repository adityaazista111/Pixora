import type { Size } from '../types.js';
import type { IconLike } from '../types.js';
type Props = {
    icon: IconLike;
    size?: Size;
};
declare const IconWrapper: import("svelte").Component<Props, {}, "">;
type IconWrapper = ReturnType<typeof IconWrapper>;
export default IconWrapper;
