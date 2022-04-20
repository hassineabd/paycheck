import { createContext, useContext, useState } from "react";

const STRINGS = {
  fr: {
    "title":            "paycheck",
    "brut.monthly":     "Brut mensuel",
    "cadre":            "Cadre",
    "year":             "Annee",
    "compute":          "Calculer",
    "result":           "Resultat",
    "net":              "Net",
    "total":            "Total cotisations",
    "error.brut.neg":   "Brut doit etre positif",
    "error.brut.huge":  "Brut trop eleve, verifie l'unite",
  },
  en: {
    "title":            "paycheck",
    "brut.monthly":     "Monthly gross",
    "cadre":            "Executive (cadre)",
    "year":             "Year",
    "compute":          "Compute",
    "result":           "Result",
    "net":              "Net",
    "total":            "Total contributions",
    "error.brut.neg":   "Gross must be positive",
    "error.brut.huge":  "Gross is too high, check the unit",
  },
};

const Ctx = createContext({ lang: "fr", t: (k) => k });

export function I18nProvider({ children }) {
  const [lang, setLang] = useState("fr");
  const t = (k) => STRINGS[lang]?.[k] || k;
  return <Ctx.Provider value={{ lang, setLang, t }}>{children}</Ctx.Provider>;
}

export function useI18n() { return useContext(Ctx); }
