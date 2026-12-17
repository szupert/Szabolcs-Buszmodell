from pathlib import Path

root = Path(__file__).resolve().parent
src = root / "src"
base = (src / "editor_v02.html").read_text(encoding="utf-8").replace("V0.2", "V0.3")
panel = (src / "map_panel.html").read_text(encoding="utf-8")
css, body = panel.split("</style>", 1)
base = base.replace("</head>", css + "</style></head>", 1).replace("<main>", "<main>" + body, 1)
base = base.replace("</body></html>", "<script>\n" + (src / "map_engine.js").read_text(encoding="utf-8") + "\n</script></body></html>", 1)
(root / "index.html").write_text(base, encoding="utf-8")
print("index.html rebuilt")
