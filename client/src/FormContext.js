import { createContext } from "react";

export const FormContext = createContext();

export const FormProvider=({childcomp})=>{
    const [localDB,setDB] = useState([])
    return(
        <FormContext.Provider
        value={{localDB,setDB}}>
            {childcomp}
        </FormContext.Provider>
    )
}
