const float radius = 16.0;
const float tension = 4.0;

uniform vec4
	u_color;
	
uniform uvec4
	u_corner,
	u_edge,
	u_quadrant;
	
float sdSquircleBox(vec2 p, vec2 b, float r, float n){
	vec2 q = abs(p) - b + r;
	vec2 c = max(q, 0.0);
	float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
	return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

out vec4 oFragColor;
void main()
{

	const float inset = 0.0;
	const float radius = radius;
	const float squircle = tension;
	const float linewidth = 1.0;
	
	vec2 size = TDPanelSize();
	vec2 pos  = TDPanelPos();
	float px  = TDPanelPixelSize();

	float lineW = linewidth * px;

	bvec4 edge     = bvec4(u_edge);   // x = bottom, y = right, z = top, w = left
	bvec4 quadrant = bvec4(u_quadrant); // x = BL, y = BR, z = TR, w = TL
	bvec4 corner   = bvec4(u_corner); // x = BL, y = BR, z = TR, w = TL

	vec2 lo = vec2(inset + lineW * 0.5);
	vec2 hi = size - lo;
	float r = clamp(radius, 0.0, 0.5 * min(hi.x - lo.x, hi.y - lo.y));

	float ext = r + inset + 2.0 * lineW + px;
	if (!edge.x) lo.y = -ext;
	if (!edge.y) hi.x = size.x + ext;
	if (!edge.z) hi.y = size.y + ext;
	if (!edge.w) lo.x = -ext;

	vec2 center   = 0.5 * (lo + hi);
	vec2 halfSize = 0.5 * (hi - lo);

	float d = sdSquircleBox(pos - center, halfSize, r, squircle);

	float aa = max(fwidth(d), 1e-5);
	float alpha = clamp((lineW * 0.5 - abs(d)) / aa + 0.5, 0.0, 1.0);

	float cut = round((inset + r) / px) * px;
	vec2 cLo = vec2(cut);
	vec2 cHi = size - cLo;
	bool inL = pos.x < cLo.x, inR = pos.x > cHi.x;
	bool inB = pos.y < cLo.y, inT = pos.y > cHi.y;

	
	vec4 color = u_color * vec4(1,1,1,alpha); 

	oFragColor = TDOutputSwizzle(color);
}
