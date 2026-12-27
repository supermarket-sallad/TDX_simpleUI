uniform vec4 	
	u_color;
	
uniform bool
	u_incr;

float rect(vec2 p, vec2 s){
	p = abs(p);
	return max(p.x - s.x, p.y - s.y);
}


out vec4 oFragColor;
void main()
{
	vec4 color = vec4(0);
	vec2 pos = TDPanelPos();
	vec2 hsize = TDPanelSize() / 2.0;
	float px = TDPanelPixelSize();
	
	float scale = 1.0 + TDPanelInside() * 0.2;
	float d = rect(pos - hsize, vec2(3, 0.5) * scale);
	if(u_incr)
		d = min(d, rect(pos - hsize, vec2(0.5, 3) * scale));
	
	color += vec4(1,1,1,smoothstep(px, 0.0, d)) * u_color;
	
	oFragColor = TDOutputSwizzle(color);
}

