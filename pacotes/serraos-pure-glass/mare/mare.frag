#version 440
// SerraOS — a Maré do progresso na Dock: preenchimento em jade, linha d'água e reflexo, num retângulo arredondado de 60 x 52
// (raio 13), nas medidas da referência aprovada por Fernando. Só recebe números: quem decide o movimento é Mare.qml.
layout(location = 0) in vec2 qt_TexCoord0;
layout(location = 0) out vec4 cor;
layout(std140, binding = 0) uniform buf {
    mat4 qt_Matrix;
    float qt_Opacity;
    float nivel;        // 0 a 1
    float onda;         // fase da onda, em radianos
    float raio;         // onde está o reflexo, na régua de 60 x 52
    float brilho;       // força do reflexo, 0 a 1
    float ponto;        // quanto mede um ponto da tela nessa régua
    vec4 alto;
    vec4 meio;
    vec4 fundo;
};
const float PI = 3.14159265;
vec4 sobre(vec4 b, vec3 c, float a) { a = clamp(a, 0.0, 1.0); return vec4(c * a + b.rgb * (1.0 - a), a + b.a * (1.0 - a)); }
float rampa(float x, float a, float b, float va, float vb) { return mix(va, vb, clamp((x - a) / (b - a), 0.0, 1.0)); }
void main() {
    vec2 q = qt_TexCoord0 * vec2(60.0, 52.0);
    vec2 d = abs(q - vec2(30.0, 26.0)) - vec2(17.0, 13.0);
    float borda = length(max(d, 0.0)) + min(max(d.x, d.y), 0.0) - 13.0;            // distância à forma, negativa por dentro
    float x = q.x / 60.0;
    float amp = 2.55 * min(1.0, min(nivel * 10.0, (1.0 - nivel) * 10.0));
    float a1 = 2.86 * PI * x + onda, a2 = 5.72 * PI * x - onda * 0.85 + 0.8;
    float w = sin(a1) + 0.22 * sin(a2);
    float agua = 52.0 * (1.0 - nivel) + amp * w;
    float incl = amp * PI / 60.0 * (2.86 * cos(a1) + 1.2584 * cos(a2));
    float dist = (q.y - agua) / sqrt(1.0 + incl * incl);                           // distância à linha d'água, positiva embaixo
    float dentro = clamp(0.5 - borda / ponto, 0.0, 1.0) * clamp(0.5 + dist / ponto, 0.0, 1.0);
    if (dentro <= 0.0 || nivel <= 0.0) { cor = vec4(0.0); return; }
    // o preenchimento, de 56 a 35 e a 59 % de opacidade
    vec2 g = vec2((q.x + 1.0) / 62.0 - 0.28, (q.y + 3.0) / 64.0);
    float t = clamp(dot(g, vec2(0.42, 1.0)) / 1.1764, 0.0, 1.0);
    vec4 c = t < 0.58 ? mix(vec4(alto.rgb, 1.0) * 0.56, vec4(meio.rgb, 1.0) * 0.35, t / 0.58)
                      : mix(vec4(meio.rgb, 1.0) * 0.35, vec4(fundo.rgb, 1.0) * 0.59, (t - 0.58) / 0.42);
    float faixa = clamp(0.5 + (borda + 0.85) / ponto, 0.0, 1.0);
    c = sobre(c, fundo.rgb, 0.29 * faixa);                                         // o contorno fino
    float linha = abs(dist);
    c = sobre(c, fundo.rgb, 0.36 * clamp(0.5 + (1.9 - linha) / ponto, 0.0, 1.0));  // a sombra da linha d'água
    float s = clamp(((x - 0.1) * 0.7 + (0.5 + w / 2.3) * 0.6) / 0.85, 0.0, 1.0);        // mais clara nas cristas de um lado e nos vales do outro
    vec3 luz = s < 0.65 ? mix(vec3(1.0), alto.rgb, s / 0.65) : mix(alto.rgb, vec3(1.0), (s - 0.65) / 0.35);
    float la = s < 0.65 ? mix(0.94, 0.70, s / 0.65) : mix(0.70, 0.84, (s - 0.65) / 0.35);
    c = sobre(c, luz, la * clamp(0.5 + (1.1 - linha) / ponto, 0.0, 1.0));          // a linha d'água
    if (brilho > 0.0) {
        float u = (q.x - raio + 0.17633 * (q.y + 3.0) + 12.0) / 24.0;
        float v = u <= 0.0 || u >= 1.0 ? 0.0 : u < 0.39 ? rampa(u, 0.0, 0.39, 0.0, 0.26) : u < 0.58 ? rampa(u, 0.39, 0.58, 0.26, 0.78)
                : u < 0.72 ? rampa(u, 0.58, 0.72, 0.78, 0.24) : rampa(u, 0.72, 1.0, 0.24, 0.0);
        c = sobre(c, vec3(0.98, 1.0, 1.0), v * brilho);
    }
    cor = c * dentro * qt_Opacity;
}
