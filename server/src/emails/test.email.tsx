import * as React from 'react';
import { Link, Row, Text } from 'react-email';
import PixoraLayout from 'src/emails/components/pixora.layout.js';
import { TestEmailProps } from 'src/repositories/email.repository.js';

export const TestEmail = ({ baseUrl, displayName }: TestEmailProps) => (
  <PixoraLayout preview="This is a test email from Pixora.">
    <Text className="m-0">
      Hey <strong>{displayName}</strong>!
    </Text>

    <Text>This is a test email from your Pixora Instance!</Text>

    <Row>
      <Link href={baseUrl}>{baseUrl}</Link>
    </Row>
  </PixoraLayout>
);

TestEmail.PreviewProps = {
  baseUrl: 'https://demo.pixora.local',
  displayName: 'Alan Turing',
} as TestEmailProps;

export default TestEmail;
