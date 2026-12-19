const float radius = 16.0;
const float tension = 4.0;
uniform sampler2D u_top;


float sdSquircleBox(vec2 p, vec2 b, float r, float n){
    vec2 q = abs(p) - b + r;
    vec2 c = max(q, 0.0);
    float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
    return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

vec2 fitBest(vec2 texSize, vec2 canvasSize){
    vec2 avail = max(canvasSize, vec2(1.0));
    return texSize * min(avail.x / texSize.x, avail.y / texSize.y);
}

out vec4 oFragColor;
void main()
{
    vec2 size = TDPanelSize();
    vec2 p = TDPanelPos() - size * 0.5;

    vec2 fitSize = fitBest(vec2(textureSize(u_top, 0)), size);
    vec2 halfFit = fitSize * 0.5;

    float r = min(radius, min(halfFit.x, halfFit.y));
    float box = sdSquircleBox(p, halfFit, r, tension);
    float mask = clamp(-box, 0.0, 1.0);

    vec4 top = texture(u_top, p / fitSize + 0.5);

    oFragColor = TDOutputSwizzle(vec4(top.rgb, top.a * mask));
}