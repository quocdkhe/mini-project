// router/admin.ts
import AdminLayout from "../layouts/AdminLayout.vue";
import AccountList from "../pages/admin/AccountList.vue";
import AddNewAccount from "../pages/admin/AddNewAccount.vue";
import ClinicList from "../pages/admin/ClinicList.vue";
import AddNewClinic from "../pages/admin/AddNewClinic.vue";
import SpecificationList from "../pages/admin/SpecificationList.vue";
import AddSpecification from "../pages/admin/AddSpecification.vue";
import UpdateSpecification from "../pages/admin/UpdateSpecification.vue";
import AdminAccount from "../pages/admin/AdminAccount.vue";
import UpdateClinic from "@/pages/admin/UpdateClinic.vue";

export default {
  path: "/admin",
  name: "Admin",
  component: AdminLayout,
  children: [
    { path: "quan-li-tai-khoan", component: AccountList },
    { path: "quan-li-tai-khoan/them-moi", component: AddNewAccount },
    { path: "danh-sach-bv", component: ClinicList },
    { path: "danh-sach-bv/them-moi", component: AddNewClinic },
    { path: "danh-sach-bv/cap-nhat/:id", component: UpdateClinic },
    { path: "cac-chuyen-khoa", component: SpecificationList },
    { path: "cac-chuyen-khoa/them-moi", component: AddSpecification },
    { path: "cac-chuyen-khoa/cap-nhat/:id", component: UpdateSpecification },
    { path: "tai-khoan-cua-toi", component: AdminAccount },
  ],
};
