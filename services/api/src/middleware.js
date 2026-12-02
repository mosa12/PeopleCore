export function auth(req,res,next){
 const token=(req.headers.authorization||"").replace("Bearer ","");
 const role=token.startsWith("demo-token:")?token.split(":")[1]:"Employee";
 req.user={id:"DEMO-USER",role}; next();
}
export const permit=(...roles)=>(req,res,next)=>roles.includes(req.user.role)||req.user.role==="Administrator"?next():res.status(403).json({error:{code:"FORBIDDEN",message:"Your role cannot perform this action"}});
export function audit(action,req){ }
