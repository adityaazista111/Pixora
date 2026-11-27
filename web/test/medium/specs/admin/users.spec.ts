import { Route } from '#lib/route.ts';
import { factory } from '#test/common/factories.ts';
import { expect, test } from '#test/medium/fixtures.ts';
import { UserStatus } from '@pixora/sdk';

test.describe('user administration', () => {
  test('lists users and creates a new one', async ({ page, data, api, app }) => {
    const { form } = app.admin.users;
    await page.goto(Route.users());
    await expect(page).toHaveTitle(/admin\.user_management/);
    await expect(page.getByText(data.user.email)).toBeVisible();

    await app.admin.users.createUserButton.click();
    await expect(page).toHaveURL(Route.newUser());
    await form.emailInput.fill('user@pixora.local');
    await form.passwordInput.fill('password');
    await form.confirmPasswordInput.fill('password');
    await form.nameInput.fill('Pixora User');
    await form.createButton.click();

    await page.waitForURL(/\/admin\/users\/[0-9a-f-]+$/);
    await expect(page.getByText('user@pixora.local')).toBeVisible();
    expect(api.createUserAdmin).toHaveBeenCalledWith({
      body: expect.objectContaining({ email: 'user@pixora.local', name: 'Pixora User', password: 'password' }),
    });
  });

  test('promotes a user to admin and revokes it again', async ({ page, data, api, app }) => {
    const { form } = app.admin.users;
    const user = factory.user({ name: 'Admin 2', email: 'admin2@pixora.local', isAdmin: false });
    data.addUsers(user);

    await page.goto(Route.editUser(user));
    await expect(form.adminSwitch).not.toBeChecked();
    await form.adminSwitch.click();
    await expect(form.adminSwitch).toBeChecked();
    await form.saveButton.click();
    await expect(page).toHaveURL(Route.viewUser(user));
    expect(api.updateUserAdmin).toHaveBeenCalledWith({
      params: { id: user.id },
      body: expect.objectContaining({ isAdmin: true }),
    });

    await page.goto(Route.editUser(user));
    await expect(form.adminSwitch).toBeChecked();
    await form.adminSwitch.click();
    await expect(form.adminSwitch).not.toBeChecked();
    await form.saveButton.click();
    await expect(page).toHaveURL(Route.viewUser(user));
    expect(api.updateUserAdmin).toHaveBeenCalledWith({
      params: { id: user.id },
      body: expect.objectContaining({ isAdmin: false }),
    });
  });

  test('a deleted user only offers restore', async ({ page, data, app }) => {
    const user = factory.user({
      name: 'Gone User',
      email: 'gone@pixora.local',
      isAdmin: false,
      deletedAt: '2026-10-01T00:00:00.000Z',
      status: UserStatus.Deleted,
    });
    data.addUsers(user);

    await page.goto(Route.viewUser(user));
    await expect(page.getByText('user_has_been_deleted')).toBeVisible();

    await expect(app.admin.users.restoreButton).toBeVisible();
    await expect(app.admin.users.editButton).toHaveCount(0);
    await expect(app.admin.users.deleteButton).toHaveCount(0);
    await expect(app.admin.users.resetPasswordButton).toHaveCount(0);
  });
});
