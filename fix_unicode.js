const fs = require("fs");

const file = "vscode.md";
let text = fs.readFileSync(file, "utf8");

// Table de conversion cyrillique → latin
const replacements = {
    'А': 'A', 'В': 'B', 'Е': 'E', 'К': 'K', 'М': 'M', 'Н': 'H', 'О': 'O', 'Р': 'P', 'С': 'C', 'Т': 'T', 'Х': 'X',
    'а': 'a', 'е': 'e', 'о': 'o', 'р': 'p', 'с': 'c', 'у': 'y', 'х': 'x', 'к': 'k', 'м': 'm', 'т': 't', 'в': 'v', 'н': 'n'
};

text = text.replace(/[\u0400-\u04FF]/g, ch => replacements[ch] || ch);

fs.writeFileSync(file, text, "utf8");
console.log("✅ Tous les caractères non latins ont été corrigés dans", file);
