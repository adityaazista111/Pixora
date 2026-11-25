import React from 'react';
import { Button, ButtonProps, Text } from 'react-email';

export const PixoraButton = ({ children, ...props }: ButtonProps) => (
  <Button
    {...props}
    className="border bg-pixora-primary rounded-full no-underline hover:no-underline text-white hover:text-gray-50 font-bold uppercase"
  >
    <Text className="my-3 mx-8">{children}</Text>
  </Button>
);
