**Target:** `https://docs.python.org/3/`  
**Environment:** Desktop browser (Safari / Chromium) & mobile viewport (390×844)
| ID | Title | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | Homepage loads without errors | 1. Open `https://docs.python.org/3/`<br>2. Open DevTools Console | HTTP 200, page title visible, no JS errors in console | To Run |
| TC-02 | Quick search with valid keyword | 1. Type `dict` in Quick search<br>2. Press Enter | Search page opens with matching documentation links | To Run |
| TC-03 | Quick search with nonexistent term | 1. Type `zzzznonexistentterm123`<br>2. Press Enter | Clear empty-results message shown without crashing | To Run |
| TC-04 | Language / version switcher | 1. Change Python version dropdown in header | Page redirects cleanly to the selected docs version | To Run |
| TC-05 | Mobile viewport readability | 1. Resize window to 390×844<br>2. Scroll horizontally and vertically | Content fits screen without horizontal overflow | To Run |
