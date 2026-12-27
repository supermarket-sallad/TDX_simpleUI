const float radius = 10.0;
const float tension = 4.0;
uniform vec4 
	u_color;
	
float sdSquircleBox(vec2 p, vec2 b, float r, float n){
	vec2 q = abs(p) - b + r;
	vec2 c = max(q, 0.0);
	float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
	return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

out vec4 oFragColor;
void main()
{
	vec2 pos = TDPanelPos();
	vec2 size = TDPanelSize();
	float pixel = TDPanelPixelSize();

	vec2 halfSize = size / 2.0;
	
	float boxSD = sdSquircleBox(pos - halfSize, halfSize * 0.8, radius, tension);
	float box = smoothstep(0.5 * pixel, -0.5 * pixel, boxSD);
	vec4 color = vec4(1,1,1,box ) * u_color;

	oFragColor = TDOutputSwizzle(color);
}

