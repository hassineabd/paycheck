import React, { useState } from "react";
import Form from "./Form";
import Result from "./Result";
import Chart from "./Chart";
import { I18nProvider, useI18n } from "./i18n";
import { useDarkMode } from "./theme";
import { calc } from "./api";
import { downloadPdf } from "./pdf";

function Inner() {
  const { t, lang, setLang } = useI18n();
  const [dark, setDark] = useDarkMode();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [params, setParams] = useState(null);

  async function onSubmit(p) {
    setParams(p);
    setLoading(true);
    try {
      setData(await calc(p));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ padding: 24, maxWidth: 700, margin: "0 auto" }}>
      <header style={{ display: "flex", justifyContent: "space-between" }}>
        <h1>{t("title")}</h1>
        <div>
          <button onClick={() => setLang(lang === "fr" ? "en" : "fr")}>{lang.toUpperCase()}</button>
          <button onClick={() => setDark(!dark)}>{dark ? "☀" : "🌙"}</button>
        </div>
      </header>
      <Form onSubmit={onSubmit} />
      {loading && <p>...</p>}
      <Result data={data} />
      <Chart rows={data?.cotisations} />
      {data && params && <button onClick={() => downloadPdf(params)}>PDF</button>}
    </div>
  );
}

export default function App() {
  return <I18nProvider><Inner /></I18nProvider>;
}
