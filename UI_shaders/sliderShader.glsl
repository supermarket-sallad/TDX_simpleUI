uniform float
	u_val;
	
uniform vec4
	u_linework,
	u_sliderColor,
	u_accent;

float hash(vec2 v){
    return fract(sin(dot(v, vec2(127.1, 311.7))) * 43758.5453);
}

float sdSquircleArc(vec2 p, vec2 c, float R, float n){
	vec2 q = abs(p - c);
	float f = pow(pow(q.x, n) + pow(q.y, n), 1.0 / n);
	vec2 g = pow(q / max(f, 1e-6), vec2(n - 1.0));
	return abs(f - R) / max(length(g), 1e-6);
}


float sdSCurve(vec2 p, vec2 a, float R, float n){
	vec2 m = a + vec2(R);     
	vec2 b = a + vec2(2.0 * R); 

	vec2 c1 = a + vec2(0.0, R);
	float d1 = (p.x >= c1.x && p.y <= c1.y)
		? sdSquircleArc(p, c1, R, n)
		: min(length(p - a), length(p - m));

	vec2 c2 = a + vec2(2.0 * R, R);
	float d2 = (p.x <= c2.x && p.y >= c2.y)
		? sdSquircleArc(p, c2, R, n)
		: min(length(p - m), length(p - b));

	return min(d1, d2);
}

float sdTrack(vec2 p, vec2 size, float lw, float n){
	float h      = 0.5 * lw;
	float y0     = floor((size.y - lw) * 0.5) + h;
	float yTop   = size.y - h;
	float yBot   = h;
	float xStart = h;
	float xEnd   = size.x - h;

	float RL = max(0.5 * (y0 - yBot), 0.0);
	float RR = max(0.5 * (yTop - y0), 0.0);

	float xL = xStart + 2.0 * RL;
	float xR = xEnd - 2.0 * RR; 

	float d = length(p - vec2(clamp(p.x, xL, xR), y0));

	float dL = sdSCurve(p, vec2(xStart, yBot), RL, n);
	float dR = sdSCurve(p, vec2(xR, y0), RR, n);
	return min(d, min(dL, dR));
}


out vec4 oFragColor;
void main()
{
	const float squircle  = 2.0; 
	const float linewidth = 1.0;


	float ppx  = TDPanelPixelSize();
	vec2  pos  = TDPanelPos()  / ppx;
	vec2  size = TDPanelSize() / ppx;

	float filled = clamp(u_val * size.x - pos.x + 0.5, 0.0, 1.0);
	
	float td = sdTrack(pos, size, linewidth, squircle);
	float trackShape = clamp(0.5 * linewidth - td + 0.5, 0.0, 1.0);



	vec4  lineColor = vec4(1,1,1, filled) * u_sliderColor;
	
	vec4 track = vec4(trackShape) * u_linework;


	vec2 uv = TDPanelUV();
	float k = uv.x * uv.x;
	float handleHeight = 0.5 * (k * 0.5 + 0.5);
	float handleWidth = mix(0.01, 0.01, k);
	
	float handleSD = abs(uv.x - (u_val * (1.0 - handleWidth * 2.0) + handleWidth )) ;
	float handle = smoothstep(fwidth(handleSD), 0.0, handleSD - handleWidth);
	handle *= smoothstep(fwidth(uv.y), 0.0, abs(uv.y - 0.5) - handleHeight);
	
	vec4 handlecolor = vec4(1,1,1,handle) * u_accent; 
	
	float hFill = smoothstep(0.0, 0.1 + u_val * 0.45, uv.x);
	float trackFill = abs(uv.y - 0.5) - 0.1 * hFill;
	trackFill = smoothstep(fwidth(trackFill) * 2.0, 0.0, trackFill) * hFill;
	trackFill *=  filled;
	



	vec4 fillColor = u_sliderColor * vec4(1,1,1, trackFill);
	vec4 color = mix(track, fillColor, fillColor.w);
	color = mix(color, handlecolor, handlecolor.w);
	
	
	

	oFragColor = TDOutputSwizzle(color);
}

