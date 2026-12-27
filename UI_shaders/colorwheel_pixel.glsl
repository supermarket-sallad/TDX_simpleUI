uniform vec2 
	u_hoveredUV, 
	u_selectedUV;

vec3 hsvtorgb(float h, float s, float v){
	return TDHSVToRGB(vec3(h,s,v)); 
}
vec3 hsvtorgb(vec3 hsv){
	return TDHSVToRGB(hsv); 
}

vec2 uvtoradial(vec2 uv){
	//-0.5..0.5

	return vec2( atan(uv.y, uv.x) / (3.14159 * 2.0) + 0.5, length(uv)*2.0);
}
out vec4 oFragColor;
void main()
{
	float aspect = TDPanelSize().x / TDPanelSize().y;
	
	vec4 color = vec4(1,0,0,1);


	vec2 uv = TDPanelUV() - 0.5;
	vec2 grad = uvtoradial(uv);
	color.rgb = hsvtorgb(grad.x, grad.y, 1.0);
	
	float circ = length(uv) - 0.5;
	circ = smoothstep(fwidth(circ), 0.0, circ);
	color *= circ;
	
	float hoveredCircle = length(uv - vec2(-0.45, 0.45)) - 0.05;
	float inCircle = length(u_hoveredUV - 0.5) - 0.5 < 0.0? 1.0 : 0.0;
	vec3 hoveredColor = hsvtorgb(vec3(uvtoradial(u_hoveredUV - 0.5), 1));
	color += vec4(hoveredColor, 1) * smoothstep(fwidth(hoveredCircle), 0.0, hoveredCircle) * inCircle * TDPanelInside();
	
	
	float selectedCircle = length(uv - u_selectedUV + 0.5) - 0.05;
	vec3 selectedcol = hsvtorgb(vec3(uvtoradial(u_selectedUV - 0.5), 1));
	
	float circleoutline = smoothstep(fwidth(selectedCircle), 0.0, abs(selectedCircle));
	float  selectcircle = smoothstep(fwidth(selectedCircle), 0.0, selectedCircle);
	color = mix(color, vec4(selectedcol, selectcircle), selectcircle);
	color *= 1.0 - circleoutline;

	oFragColor = TDOutputSwizzle(color);
}

