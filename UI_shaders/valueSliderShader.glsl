uniform vec3 
	u_rgb;
	
uniform float 
	u_val;	
	
out vec4 oFragColor;
void main()
{
	vec2 uv = TDPanelUV();
	float t = uv.y - u_val;
	
	float handle = smoothstep(fwidth(t), 0.0, abs(t) - 0.025);
	
	float w = abs(uv.x - 0.5) - 0.2;
	w = smoothstep(fwidth(w), 0.0, w);
	vec4 color = mix(vec4(u_rgb * uv.y, w), vec4(1, 1, 1, handle), handle);
	oFragColor = TDOutputSwizzle(color);
}

