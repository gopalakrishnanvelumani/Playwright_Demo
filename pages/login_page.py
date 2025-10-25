class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator("//input[@id ='username']")
        self.password = page.locator("//input[@id ='password']")
        self.privacy = page.locator("//input[@id ='privacyPolicy']")
        self.submit = page.locator("//button[@type ='submit']")
        # self.invalid = page.locator("//p[text()='Invalid username or password']")

    async def navigate(self, url):
        await self.page.goto(url)

    async def login(self, username, password):
        await self.username.fill(username)
        await self.password.fill(password)
        await self.privacy.click()
        await self.submit.click()

    async def pageTitle(self):
        return await self.page.title()

    async def Invalid_credentials(self):
        return self.page.get_by_text("Invalid username or password")
