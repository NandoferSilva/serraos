// SerraOS — Tempo: o nome da cidade. A busca devolve "Campos do Jordão, Campos do Jordão, São Paulo, Brasil".
.pragma library
const SIGLAS = { "acre": "AC", "alagoas": "AL", "amapa": "AP", "amazonas": "AM", "bahia": "BA", "ceara": "CE", "distrito federal": "DF", "espirito santo": "ES",
    "goias": "GO", "maranhao": "MA", "mato grosso": "MT", "mato grosso do sul": "MS", "minas gerais": "MG", "para": "PA", "paraiba": "PB", "parana": "PR",
    "pernambuco": "PE", "piaui": "PI", "rio de janeiro": "RJ", "rio grande do norte": "RN", "rio grande do sul": "RS", "rondonia": "RO", "roraima": "RR",
    "santa catarina": "SC", "sao paulo": "SP", "sergipe": "SE", "tocantins": "TO" }
function simples(t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim() }
// "||latitude||longitude" vem junto no lugar guardado; só o nome interessa
function partes(nome) {
    const p = String(nome || "").split("||")[0].split(",").map((x) => x.trim()).filter((x) => x !== "")
    const pais = p.length > 1 ? p[p.length - 1] : ""
    return { cidade: p[0] || "", estado: p.length > 2 ? p[p.length - 2] : "", municipio: p.length > 3 ? p[1] : "", pais: pais, brasil: /^bra[sz]il$/.test(simples(pais)) }
}
// "São Paulo · SP" no Brasil; "Medellín · Colômbia" fora
function curto(nome) {
    const p = partes(nome), uf = p.brasil ? SIGLAS[simples(p.estado)] : ""
    return p.cidade + (uf ? " · " + uf : p.pais && !p.brasil ? " · " + p.pais : "")
}
// a segunda linha de um resultado da busca: o que distingue duas cidades de mesmo nome
function onde(nome) {
    const p = partes(nome)
    return [p.municipio && simples(p.municipio) !== simples(p.cidade) ? p.municipio : "", p.estado, p.pais].filter((x) => x !== "").join(", ")
}
