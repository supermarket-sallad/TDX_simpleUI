const float radius = 16.0;
const float tension = 4.0;

uniform vec4 
	u_color;


float sdSquircleBox(vec2 p, vec2 b, float r, float n){
    vec2 q = abs(p) - b + r;
    vec2 c = max(q, 0.0);
    float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
    return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

uniform float 
	u_val;
out vec4 oFragColor;
void main()
{

	vec2 pos = TDPanelPos();
	vec2 size = TDPanelSize();
	float pixel = TDPanelPixelSize();
	vec2 halfSize = size / 2.0;
	
	float box = sdSquircleBox(pos - halfSize, halfSize, radius, tension);
	vec2 uv = TDPanelUV();
	float t = - ((1.0 - uv.x) - u_val);
	t = smoothstep(0.0, 1.0, t);

	vec4 color = vec4(1,1,1,t) * u_color;
	color *= clamp(-box, 0.0, 1.0);
	oFragColor = TDOutputSwizzle(color);
}

