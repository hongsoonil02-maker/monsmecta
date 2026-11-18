with open('src/App.jsx', 'r', encoding='utf-8') as f:
    text = f.read()

# Remove imports
text = text.replace("import VetRestrictedSection from './components/VetRestrictedSection';\n", "")
text = text.replace("import VetRestrictedSection from './components/VetRestrictedSection';\r\n", "")
text = text.replace("const GeneralNoticeModal = lazy(() => import('./components/GeneralNoticeModal'));\n", "")
text = text.replace("const GeneralNoticeModal = lazy(() => import('./components/GeneralNoticeModal'));\r\n", "")

# Remove usages
text = text.replace("        <VetRestrictedSection onOpenSampleModal={() => setIsSampleModalOpen(true)} />\n", "")
text = text.replace("        <VetRestrictedSection onOpenSampleModal={() => setIsSampleModalOpen(true)} />\r\n", "")
text = text.replace("        <GeneralNoticeModal />\n", "")
text = text.replace("        <GeneralNoticeModal />\r\n", "")

with open('src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(text)

print("App.jsx barriers removed successfully!")

