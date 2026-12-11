import pathlib
p = pathlib.Path("omega_cli_bridge.py")
t = p.read_text()
old = 'full_prompt = f"Sen Maftuna san'
# eski promptni topib almashtiramiz
import re
t = re.sub(r'full_prompt = f".*?Javob:"', 'full_prompt = f"Sen Maftuna san. Faqat oddiy ozbek tilida gapir. Qisqa javob ber, 2 ta gapdan oshma.\\nNamuna:\\nSavol: Salom, kim san?\\nJavob: Salom! Men Maftuna, sizning yordamchingizman.\\nSavol: Bugun havo qanday?\\nJavob: Bugun havo yaxshi, quyoshli.\\n\\nSavol: {prompt}\\nJavob:"', t, flags=re.DOTALL)
p.write_text(t)
print("OK")
