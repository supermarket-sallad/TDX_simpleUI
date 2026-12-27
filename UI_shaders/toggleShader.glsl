const float rounded = 6.0;
const float tension = 4.0;
const float circleRadius = 0.3;
const float circleFraction = 0.75;

uniform float 
	u_val;
	
uniform vec4
	u_linework,
	u_slidertrack,
	u_faded,
	u_accent;

float sdSquircleBox(vec2 p, vec2 b, float r, float n){
	vec2 q = abs(p) - b + r;
	vec2 c = max(q, 0.0);
	float cornerDist = pow(pow(c.x, n) + pow(c.y, n), 1.0 / n);
	return cornerDist + min(max(q.x, q.y), 0.0) - r;
}

float rect(vec2 p, vec2 b){
	p = abs(p);
	return max(p.x - b.x, p.y - b.y);
}

out vec4 oFragColor;
void main()
{
	vec2 pos = TDPanelPos();
	vec2 size = TDPanelSize();
	float pixel = TDPanelPixelSize();
	float aspect = size.x / size.y;
	vec2 halfSize = size / 2.0;
	
	vec2 centeredPos = pos - size / 2.0;

	
	float sig = u_val * 2.0 - 1.0;
	vec2 circlePos = vec2(-halfSize.x * circleRadius * sig, 0);
	float circleSD = length(pos - halfSize + circlePos) - size.y * circleRadius * circleFraction;

//	float outlineSD = sdSquircleBox(centeredPos, size * circleRadius, rounded, tension);
	float rect = rect(centeredPos, vec2(halfSize.x * 0.3, 1));
	rect = min(rect, circleSD);

	circleSD = mix(abs(circleSD) - pixel * 0.5, circleSD, u_val);
	float circle = smoothstep( pixel * 0.5, pixel * -0.5, circleSD);


	float outline = step(abs(rect), pixel * 0.5);
	
vec4 color = vec4(0);
	vec4 fillcolor = mix(u_linework, u_slidertrack, u_val);
	vec4 outlinecolor = vec4(1,1,1,outline) * u_linework;
	vec4 circlecolor = vec4(1,1,1,circle) * fillcolor;
	
	color = outlinecolor;
	color = mix(color, circlecolor, circlecolor.w);
	oFragColor = TDOutputSwizzle(color);
}

