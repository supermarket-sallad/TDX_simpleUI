uniform float 
	u_val;
	
uniform vec4
	u_color;
	
float rect(vec2 p, vec2 b){
	p = abs(p);
	return max(p.x - b.x, p.y - b.y);
}

float sdTri( in vec2 p, in float r ){
    const float k = sqrt(3.0);
    p.x = abs(p.x) - r;
    p.y = p.y + r/k;
    if( p.x+k*p.y>0.0 ) p = vec2(p.x-k*p.y,-k*p.x-p.y)/2.0;
    p.x -= clamp( p.x, -2.0*r, 0.0 );
    return -length(p)*sign(p.y);
}

float downTri(vec2 p, float r){
	p *= vec2(1,-1); 
	float tri = sdTri(p, r); 
	tri = max(tri, -sdTri(p - vec2(0, -r * 1.0), r));
	return tri;
} 

float bracket(vec2 pos, vec2 halfSize, float width, float on){
	float open = rect(pos, vec2(width * 4.0, width * 1.));
	float closed = downTri(pos, width * 3.0);
	return mix(closed, open, on);
}

out vec4 oFragColor;
void main()
{
	vec4 color = vec4(0);
	vec2 pos = TDPanelPos();
	vec2 halfSize = TDPanelSize() / 2.0;
	float px = TDPanelPixelSize();
	
	float shape = bracket(pos - halfSize - vec2(0, 0), halfSize * vec2(0.5, 1), 1.0, u_val);
	shape = smoothstep(px, 0.0, shape);
	color = u_color * vec4(1,1,1,shape);
	oFragColor = TDOutputSwizzle(color);
}

