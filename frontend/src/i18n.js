import { createContext, useContext, useState } from "react";

const STRINGS = {
  fr: {},
  en: {},
};

const Ctx = createContext({ lang: "fr", t: (k) => k });

export function I18nProvider({ children }) {
  const [lang, setLang] = useState("fr");
  const t = (k) => (STRINGS[lang][k] || k);
  return <Ctx.Provider value={{ lang, setLang, t }}>{children}</Ctx.Provider>;
}

export function useI18n() { return useContext(Ctx); }
